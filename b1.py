"""
Trace luồng xử lý khi gọi /getStudents

Frontend gửi request đến API /getStudents.

Backend nhận request, xử lý và trả về dữ liệu.

Tuy nhiên, dữ liệu trả về không phải là JSON array mà là một chuỗi string (ví dụ: "[{'id':1,'name':'A'}]").

Kết quả: frontend coi đó là text, không parse được thành JSON list → hiển thị sai.

Vì sao FastAPI không nên trả về string trong API JSON

FastAPI tự động chuyển đổi Python dict, list sang JSON hợp lệ.

Nếu ta dùng return str(data) hoặc nối chuỗi, FastAPI sẽ coi đó là plain text, không phải JSON.

Frontend khi nhận sẽ không parse được thành object → lỗi hiển thị.

Lỗi trong thiết kế REST endpoint (naming convention)

Endpoint hiện tại là /getStudents. Đây là kiểu đặt tên theo hành động (imperative).

RESTful API chuẩn khuyến nghị dùng danh từ số nhiều để biểu diễn resource.

Do đó, endpoint nên là /students thay vì /getStudents.
"""
from fastapi import FastAPI

app = FastAPI()
students = [
    {"id": 1, "name": "Nguyễn Văn A", "year": 2022},
    {"id": 2, "name": "Trần Thị B", "year": 2021},
    {"id": 3, "name": "Lê Văn C", "year": 2020},
    {"id": 4, "name": "Phạm Thị D", "year": 2023},
    {"id": 5, "name": "Hoàng Văn E", "year": 2022},
]

# Endpoint chuẩn RESTful
@app.get("/students")
def get_students():
    # Trả về JSON array đúng chuẩn
    return students
