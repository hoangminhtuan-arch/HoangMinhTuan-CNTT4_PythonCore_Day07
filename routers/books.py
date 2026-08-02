from fastapi import APIRouter, HTTPException
from schemas import Book

router = APIRouter(
    prefix="/api/v1/books"
)

danh_sach_sach = [
    {
        "id": 1,
        "ten_sach": "Naruto",
        "tac_gia": "Kishimoto Masashi",
        "nam_xuat_ban": 1988,
        "so_luong": 5
    },
    {
        "id": 2,
        "ten_sach": "Doraemon",
        "tac_gia": "Fujiko F. Fujio",
        "nam_xuat_ban": 2016,
        "so_luong": 8
    },
    {
        "id": 3,
        "ten_sach": "Conan",
        "tac_gia": "Aoyama Gōshō",
        "nam_xuat_ban": 2008,
        "so_luong": 4
    }
]
# POST
@router.post("", response_model=Book)
def create_book(book: Book):
    for item in danh_sach_sach:
        if item["id"] == book.id:
            raise HTTPException(
                status_code=400,
                detail=f"Sách có id {book.id} đã tồn tại"
            )
    danh_sach_sach.append(book.model_dump())
    return book

# GET ALL
@router.get("", response_model=list[Book])
def get_all_books():
    return danh_sach_sach

# GET BY ID
@router.get("/{book_id}", response_model=Book)
def get_book(book_id: int):
    for book in danh_sach_sach:
        if book["id"] == book_id:
            return book
    raise HTTPException(
        status_code=404,
        detail=f"Không tìm thấy sách với id: {book_id}"
    )

# UPDATE
@router.put("/{book_id}", response_model=Book)
def update_book(book_id: int, new_book: Book):
    for index, book in enumerate(danh_sach_sach):
        if book["id"] == book_id:
            danh_sach_sach[index] = new_book.model_dump()
            return new_book
    raise HTTPException(
        status_code=404,
        detail=f"Không tìm thấy sách với id: {book_id}"
    )
# DELETE
@router.delete("/{book_id}", response_model=Book)
def delete_book(book_id: int):
    for index, book in enumerate(danh_sach_sach):
        if book["id"] == book_id:
            return danh_sach_sach.pop(index)
    raise HTTPException(
        status_code=404,
        detail=f"Không tìm thấy sách với id: {book_id}"
    )