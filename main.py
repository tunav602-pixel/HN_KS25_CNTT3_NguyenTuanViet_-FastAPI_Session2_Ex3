from fastapi import FastAPI
# from pydantic

app = FastAPI()

# Dữ liệu gốc
students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"},
]

# input của bài toán là dữ liệu gốc 
@app.get("/students/active")
def get_student():
    data = []
    for emp in students:
        if emp["status"] == "active":
            data.append(emp)

    if not data:
        return {"message": " Không có sinh viên đang học", "data": []}

    return {"message": "Danh sách sinh viên đang học", "data": data}
'''
OUTPUT:
{
    "message": "Danh sách sinh viên đang học",
    "data": [
        {
            "id": 1,
            "name": "An",
            "status": "active"
        },
        {
            "id": 3,
            "name": "Cuong",
            "status": "active"
        }
    ]
}
'''
