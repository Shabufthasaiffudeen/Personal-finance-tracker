from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.db.models import Category, Transaction
from app.schemas.transaction import TransactionCreate, TransactionUpdate


def _validate_category_access(db: Session, category_id: int | None, user_id: int) -> None:
	if category_id is None:
		return

	category = db.query(Category).filter(Category.id == category_id).first()
	if not category:
		raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Category not found")
	if category.user_id is not None and category.user_id != user_id:
		raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Category not allowed")


def create_transaction(db: Session, user_id: int, payload: TransactionCreate) -> Transaction:
	_validate_category_access(db, payload.category_id, user_id)
	transaction = Transaction(user_id=user_id, **payload.model_dump())
	db.add(transaction)
	db.commit()
	db.refresh(transaction)
	return transaction


def list_transactions(
	db: Session,
	user_id: int,
	skip: int = 0,
	limit: int = 20,
	transaction_type: str | None = None,
	category_id: int | None = None,
) -> list[Transaction]:
	query = db.query(Transaction).filter(Transaction.user_id == user_id)
	if transaction_type:
		query = query.filter(Transaction.transaction_type == transaction_type)
	if category_id:
		query = query.filter(Transaction.category_id == category_id)

	return query.order_by(Transaction.occurred_at.desc()).offset(skip).limit(limit).all()


def get_transaction(db: Session, user_id: int, transaction_id: int) -> Transaction:
	transaction = db.query(Transaction).filter(Transaction.id == transaction_id, Transaction.user_id == user_id).first()
	if not transaction:
		raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Transaction not found")
	return transaction


def update_transaction(db: Session, user_id: int, transaction_id: int, payload: TransactionUpdate) -> Transaction:
	transaction = get_transaction(db, user_id, transaction_id)
	updates = payload.model_dump(exclude_unset=True)
	_validate_category_access(db, updates.get("category_id"), user_id)

	for field, value in updates.items():
		setattr(transaction, field, value)

	db.commit()
	db.refresh(transaction)
	return transaction


def delete_transaction(db: Session, user_id: int, transaction_id: int) -> None:
	transaction = get_transaction(db, user_id, transaction_id)
	db.delete(transaction)
	db.commit()
