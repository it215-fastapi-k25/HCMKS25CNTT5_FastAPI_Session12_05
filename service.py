from datetime import datetime

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from models import DiscountModel


def find_discount_by_id(db: Session, discount_id: int):
    """Tim ma giam gia theo id (chi lay ma chua bi xoa mem), tra ve None neu khong ton tai."""
    return db.query(DiscountModel).filter(
        DiscountModel.id == discount_id,
        DiscountModel.is_deleted == False  # noqa: E712
    ).first()


def delete_discount_service(db: Session, discount_id: int):
   
    discount = find_discount_by_id(db, discount_id)

    if discount is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Mã giảm giá không tồn tại trong hệ thống"
        )

    if discount.is_active:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Không thể xóa mã giảm giá đang hoạt động. Vui lòng vô hiệu hóa mã trước khi xóa."
        )

    deleted_discount_info = {
        "id": discount.id,
        "code": discount.code,
        "description": discount.description,
        "discount_percent": discount.discount_percent
    }


    db.delete(discount)

    db.commit()

    return deleted_discount_info


def soft_delete_discount_service(db: Session, discount_id: int):

    discount = find_discount_by_id(db, discount_id)

    if discount is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Mã giảm giá không tồn tại trong hệ thống"
        )

    if discount.is_active:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Không thể xóa mã giảm giá đang hoạt động. Vui lòng vô hiệu hóa mã trước khi xóa."
        )

    discount.is_deleted = True
    discount.deleted_at = datetime.now()

    
    db.commit()
    db.refresh(discount)

    return {
        "id": discount.id,
        "code": discount.code,
        "description": discount.description,
        "discount_percent": discount.discount_percent,
        "deleted_at": discount.deleted_at
    }
