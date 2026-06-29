from fastapi import FastAPI

app = FastAPI()

books = [
    {"id": 1, "title": "Python Basic", "quantity": 12},
    {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
    {"id": 3, "title": "Clean Code", "quantity": 5},
    {"id": 4, "title": "Database Design", "quantity": 0},
    {"id": 5, "title": "Web API Design", "quantity": 20}
]

@app.get("/books/low-stock")
def get_books():
    low_stock = []
    for book in books:
        if "quantity" not in book:
            continue

        if book["quantity"] < 0:
            continue

        if book["quantity"] >= 5:
            low_stock.append(book)
    
    if not low_stock:
        return {
            "message" : "Không có sách nào sắp hết hàng",
            "data" : []
        }
    
    return {
        "message": "Danh sách sắp hết hàng",
        "data": low_stock
    }

# Cách 2:
# low_stock = [
#     book
#     for book in books
#     if "quantity" in book
#     and book["quantity"] >= 0
#     and book["quantity"] <= 5
# ]


# Input là danh sách các quyển sách (books)

# Output mong muốn
# API trả về một đối tượng JSON gồm:
# message: thông báo kết quả
# data: danh sách các sách sắp hết hàng

# Điều kiện xác định sách sắp hết hàng: quantity <= 5

# Đề xuất 2 giải pháp:
# 1. Sử dụng vòng lặp for
# 2. Sử dụng list comprehension

# Chọn giải pháp sử dụng vòng lặp for.

# Lý do
# Dễ đọc và dễ hiểu.
# Dễ bổ sung thêm các điều kiện kiểm tra dữ liệu.
# Thuận tiện khi cần ghi log hoặc xử lý nghiệp vụ phức tạp.
# Phù hợp với các API thực tế vì logic rõ ràng và dễ bảo trì.