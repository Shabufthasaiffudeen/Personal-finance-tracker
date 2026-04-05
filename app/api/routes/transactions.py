from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.core.dependencies import get_current_user, get_db
from app.db.models import User
from app.schemas.transaction import TransactionCreate, TransactionRead, TransactionUpdate
from app.services.transaction_service import (
	create_transaction,
	delete_transaction,
	get_transaction,
	list_transactions,
	update_transaction,
)

router = APIRouter(prefix="/transactions", tags=["transactions"])


@router.post("", response_model=TransactionRead, status_code=status.HTTP_201_CREATED)
def create_transaction_route(
	payload: TransactionCreate,
	db: Session = Depends(get_db),
	current_user: User = Depends(get_current_user),
):
	return create_transaction(db, current_user.id, payload)


@router.get("", response_model=list[TransactionRead])
def list_transactions_route(
	skip: int = Query(default=0, ge=0),
	limit: int = Query(default=20, ge=1, le=100),
	transaction_type: str | None = Query(default=None),
	category_id: int | None = Query(default=None),
	db: Session = Depends(get_db),
	current_user: User = Depends(get_current_user),
):
	return list_transactions(db, current_user.id, skip, limit, transaction_type, category_id)


@router.get("/{transaction_id}", response_model=TransactionRead)
def get_transaction_route(
	transaction_id: int,
	db: Session = Depends(get_db),
	current_user: User = Depends(get_current_user),
):
	return get_transaction(db, current_user.id, transaction_id)


@router.put("/{transaction_id}", response_model=TransactionRead)
def update_transaction_route(
	transaction_id: int,
	payload: TransactionUpdate,
	db: Session = Depends(get_db),
	current_user: User = Depends(get_current_user),
):
	return update_transaction(db, current_user.id, transaction_id, payload)


@router.delete("/{transaction_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_transaction_route(
	transaction_id: int,
	db: Session = Depends(get_db),
	current_user: User = Depends(get_current_user),
):
	delete_transaction(db, current_user.id, transaction_id)
