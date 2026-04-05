from datetime import UTC, date, datetime

from sqlalchemy import Date, DateTime, Enum, Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.database import Base


class User(Base):
	__tablename__ = "users"

	id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
	email: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)
	hashed_password: Mapped[str] = mapped_column(String(255), nullable=False)
	created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(UTC), nullable=False)

	categories: Mapped[list["Category"]] = relationship(back_populates="owner", cascade="all, delete")
	transactions: Mapped[list["Transaction"]] = relationship(back_populates="owner", cascade="all, delete")
	budgets: Mapped[list["Budget"]] = relationship(back_populates="owner", cascade="all, delete")


class Category(Base):
	__tablename__ = "categories"

	id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
	name: Mapped[str] = mapped_column(String(100), nullable=False, index=True)
	user_id: Mapped[int | None] = mapped_column(ForeignKey("users.id"), nullable=True)

	owner: Mapped[User | None] = relationship(back_populates="categories")
	transactions: Mapped[list["Transaction"]] = relationship(back_populates="category")
	budgets: Mapped[list["Budget"]] = relationship(back_populates="category")


class Transaction(Base):
	__tablename__ = "transactions"

	id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
	user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False, index=True)
	category_id: Mapped[int | None] = mapped_column(ForeignKey("categories.id"), nullable=True)
	amount: Mapped[float] = mapped_column(Float, nullable=False)
	transaction_type: Mapped[str] = mapped_column(Enum("income", "expense", name="transaction_type"), nullable=False)
	description: Mapped[str | None] = mapped_column(Text, nullable=True)
	occurred_at: Mapped[date] = mapped_column(Date, nullable=False)
	created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(UTC), nullable=False)

	owner: Mapped[User] = relationship(back_populates="transactions")
	category: Mapped[Category | None] = relationship(back_populates="transactions")


class Budget(Base):
	__tablename__ = "budgets"

	id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
	user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False, index=True)
	category_id: Mapped[int] = mapped_column(ForeignKey("categories.id"), nullable=False, index=True)
	month: Mapped[str] = mapped_column(String(7), nullable=False, index=True)
	monthly_limit: Mapped[float] = mapped_column(Float, nullable=False)
	created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(UTC), nullable=False)

	owner: Mapped[User] = relationship(back_populates="budgets")
	category: Mapped[Category] = relationship(back_populates="budgets")
