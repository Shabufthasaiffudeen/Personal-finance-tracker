from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.dependencies import get_current_user, get_db
from app.db.models import Category, User
from app.schemas.category import CategoryCreate, CategoryRead, CategoryUpdate

router = APIRouter(prefix="/categories", tags=["categories"])


@router.get("", response_model=list[CategoryRead])
def list_categories(
	db: Session = Depends(get_db),
	current_user: User = Depends(get_current_user),
):
	return (
		db.query(Category)
		.filter((Category.user_id.is_(None)) | (Category.user_id == current_user.id))
		.order_by(Category.name.asc())
		.all()
	)


@router.post("", response_model=CategoryRead, status_code=status.HTTP_201_CREATED)
def create_category(
	payload: CategoryCreate,
	db: Session = Depends(get_db),
	current_user: User = Depends(get_current_user),
):
	category = Category(name=payload.name, user_id=current_user.id)
	db.add(category)
	db.commit()
	db.refresh(category)
	return category


@router.put("/{category_id}", response_model=CategoryRead)
def update_category(
	category_id: int,
	payload: CategoryUpdate,
	db: Session = Depends(get_db),
	current_user: User = Depends(get_current_user),
):
	category = db.query(Category).filter(Category.id == category_id, Category.user_id == current_user.id).first()
	if not category:
		raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Category not found")

	category.name = payload.name
	db.commit()
	db.refresh(category)
	return category


@router.delete("/{category_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_category(
	category_id: int,
	db: Session = Depends(get_db),
	current_user: User = Depends(get_current_user),
):
	category = db.query(Category).filter(Category.id == category_id, Category.user_id == current_user.id).first()
	if not category:
		raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Category not found")

	db.delete(category)
	db.commit()
