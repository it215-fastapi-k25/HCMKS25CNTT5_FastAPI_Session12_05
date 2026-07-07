from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from database import get_db
from service import delete_discount_service

app = FastAPI()


@app.delete("/discounts/{discount_id}", tags=["Discounts"])
def delete_discount(
    discount_id: int,
    db: Session = Depends(get_db)
):

    deleted_discount = delete_discount_service(db, discount_id)

    return {
        "message": "Xóa mã giảm giá thành công",
        "data": deleted_discount
    }
