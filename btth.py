from fastapi import FastAPI,HTTPException

app = FastAPI()

courses = [
    {
        "id": 1,
        "code": "PY101",
        "name": "Python Basic",
        "level": "beginner",
        "price": 1500000
    },
    {
        "id": 2,
        "code": "FA101",
        "name": "FastAPI Basic",
        "level": "beginner",
        "price": 2000000
    }
]


@app.get("/health")
def get_health():
    return {

  "message": "API is running"

}

@app.get("/course")
def get_course():
    return courses

@app.get("/courses/{course_id}")
def get_courses(course_id):
    if course_id <= 0:
        return {
            'message':'ID phải lớn hơn không'
        }
    for course in courses:
        if course_id == course['id']:
            return course
    
    raise HTTPException (status_code=404, detail="Không tìm thấy khóa học")
