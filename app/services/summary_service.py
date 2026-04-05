from datetime import date

from sqlalchemy import and_
from sqlalchemy.orm import Session

from app.db.models import Budget, Category, Transaction


def _month_range(month: str) -> tuple[date, date]:
	year, month_num = month.split("-")
	start = date(int(year), int(month_num), 1)
	if int(month_num) == 12:
		end = date(int(year) + 1, 1, 1)
	else:
		end = date(int(year), int(month_num) + 1, 1)
	return start, end


def monthly_summary(db: Session, user_id: int, month: str) -> dict:
	start_date, end_date = _month_range(month)
	rows = (
		db.query(Transaction)
		.filter(
			Transaction.user_id == user_id,
			Transaction.occurred_at >= start_date,
			Transaction.occurred_at < end_date,
		)
		.all()
	)

	total_income = sum(t.amount for t in rows if t.transaction_type == "income")
	total_expense = sum(t.amount for t in rows if t.transaction_type == "expense")

	by_category: dict[str, float] = {}
	for t in rows:
		if t.transaction_type != "expense":
			continue
		if t.category_id:
			category = db.query(Category).filter(Category.id == t.category_id).first()
			name = category.name if category else "Uncategorized"
		else:
			name = "Uncategorized"
		by_category[name] = by_category.get(name, 0.0) + t.amount

	return {
		"month": month,
		"total_income": round(total_income, 2),
		"total_expenses": round(total_expense, 2),
		"balance": round(total_income - total_expense, 2),
		"expenses_by_category": by_category,
	}


def budget_alerts(db: Session, user_id: int, month: str) -> list[dict]:
	start_date, end_date = _month_range(month)
	budgets = db.query(Budget).filter(Budget.user_id == user_id, Budget.month == month).all()
	alerts: list[dict] = []

	for budget in budgets:
		spent = (
			db.query(Transaction)
			.filter(
				and_(
					Transaction.user_id == user_id,
					Transaction.category_id == budget.category_id,
					Transaction.transaction_type == "expense",
					Transaction.occurred_at >= start_date,
					Transaction.occurred_at < end_date,
				)
			)
			.all()
		)
		spent_total = round(sum(item.amount for item in spent), 2)

		if spent_total > budget.monthly_limit:
			category = db.query(Category).filter(Category.id == budget.category_id).first()
			category_name = category.name if category else "Unknown"
			alerts.append(
				{
					"category": category_name,
					"month": month,
					"spent": spent_total,
					"budget": budget.monthly_limit,
					"message": f"Budget exceeded for {category_name}",
				}
			)

	return alerts
