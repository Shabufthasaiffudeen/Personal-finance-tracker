from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.dependencies import get_current_user, get_db
from app.db.models import Budget, Category, User
from app.schemas.transaction import BudgetCreate, BudgetRead, BudgetUpdate
from app.services.summary_service import budget_alerts, monthly_summary

router = APIRouter(prefix="/summary", tags=["summary"])


@router.get("/{month}")
def get_monthly_summary(
	month: str,
	db: Session = Depends(get_db),
	current_user: User = Depends(get_current_user),
):
	return monthly_summary(db, current_user.id, month)


@router.get("/{month}/alerts")
def get_budget_alerts(
	month: str,
	db: Session = Depends(get_db),
	current_user: User = Depends(get_current_user),
):
	return {"alerts": budget_alerts(db, current_user.id, month)}


@router.post("/budgets", response_model=BudgetRead, status_code=status.HTTP_201_CREATED)
def create_budget(
	payload: BudgetCreate,
	db: Session = Depends(get_db),
	current_user: User = Depends(get_current_user),
):
	category = db.query(Category).filter(Category.id == payload.category_id).first()
	if not category:
		raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Category not found")
	if category.user_id is not None and category.user_id != current_user.id:
		raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Category not allowed")

	existing = (
		db.query(Budget)
		.filter(
			Budget.user_id == current_user.id,
			Budget.category_id == payload.category_id,
			Budget.month == payload.month,
		)
		.first()
	)
	if existing:
		raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Budget already exists for this month")

	budget = Budget(user_id=current_user.id, **payload.model_dump())
	db.add(budget)
	db.commit()
	db.refresh(budget)
	return budget


@router.get("/budgets/{month}", response_model=list[BudgetRead])
def list_budgets(
	month: str,
	db: Session = Depends(get_db),
	current_user: User = Depends(get_current_user),
):
	return db.query(Budget).filter(Budget.user_id == current_user.id, Budget.month == month).all()


@router.put("/budgets/{budget_id}", response_model=BudgetRead)
def update_budget(
	budget_id: int,
	payload: BudgetUpdate,
	db: Session = Depends(get_db),
	current_user: User = Depends(get_current_user),
):
	budget = db.query(Budget).filter(Budget.id == budget_id, Budget.user_id == current_user.id).first()
	if not budget:
		raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Budget not found")

	budget.monthly_limit = payload.monthly_limit
	db.commit()
	db.refresh(budget)
	return budget


@router.delete("/budgets/{budget_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_budget(
	budget_id: int,
	db: Session = Depends(get_db),
	current_user: User = Depends(get_current_user),
):
	budget = db.query(Budget).filter(Budget.id == budget_id, Budget.user_id == current_user.id).first()
	if not budget:
		raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Budget not found")

	db.delete(budget)
	db.commit()
