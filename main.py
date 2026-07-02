# Dữ liệu/Endpoint gửi lên                        Kết quả hiện tại (HTTP + Body)                                              Kết quả đúng mong muốn                                  Lỗi phát hiện
# PUT /orders/999/status với status="SHIPPING"    200 OK{"statusCode":200,"message":"Cập nhật thành công","data":null}        404 Not Found {"detail":"Order not found"}              Không dùng raise HTTPException(404), chỉ print() nên luồng xử lý vẫn tiếp tục chạy
# PUT /orders/1/status với status="TRONG_SANG"    200 OK{"error":"Trạng thái không hợp lệ"}                                   400 Bad Request {"detail":"Trạng thái không hợp lệ"}    Trả lỗi bằng return thay vì raise HTTPException(400), sai chuẩn RESTful

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

VALID_STATUS = ["PENDING", "SHIPPING", "DELIVERED"]

orders_db = [
    {"id": 1, "customer_name": "Nguyen Van A", "status": "PENDING"},
    {"id": 2, "customer_name": "Tran Thi B", "status": "SHIPPING"}
]

class StatusUpdate(BaseModel):
    status: str

@app.put("/orders/{order_id}/status")
def update_order_status(order_id: int, data: StatusUpdate):
    order = next((o for o in orders_db if o["id"] == order_id), None)

    if not order:
        raise HTTPException(status_code=404, detail="Order not found")

    if data.status not in VALID_STATUS:
        raise HTTPException(status_code=400, detail="Trạng thái không hợp lệ")

    order["status"] = data.status

    return {"statusCode": 200, "message": "Cập nhật thành công", "data": order}