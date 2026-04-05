from datetime import date, datetime
from typing import Literal

from pydantic import BaseModel, Field


class TransactionCreate(BaseModel):
	amount: float = Field(gt=0)
	transaction_type: Literal["income", "expense"]
	description: str | None = Field(default=None, max_length=500)
	category_id: int | None = None
	occurred_at: date


class TransactionUpdate(BaseModel):
	amount: float | None = Field(default=None, gt=0)
	transaction_type: Literal["income", "expense"] | None = None
	description: str | None = Field(default=None, max_length=500)
	category_id: int | None = None
	occurred_at: date | None = None


class TransactionRead(BaseModel):
	id: int
	user_id: int
	amount: float
	transaction_type: str
	description: str | None
	category_id: int | None
	occurred_at: date
	created_at: datetime

	model_config = {"from_attributes": True}


class BudgetCreate(BaseModel):
	category_id: int
	month: str = Field(pattern=r"^\d{4}-\d{2}$")
	monthly_limit: float = Field(gt=0)


class BudgetUpdate(BaseModel):
	monthly_limit: float = Field(gt=0)


class BudgetRead(BaseModel):
	id: int
	user_id: int
	category_id: int
	month: str
	monthly_limit: float

	model_config = {"from_attributes": True}
