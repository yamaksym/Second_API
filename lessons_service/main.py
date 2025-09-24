from fastapi import FastAPI

app = FastAPI(title="Lessons service")
LESSONS = [
    {"id": 1, "title": "What is API"},
    {"id": 2, "title": "HTTP methods"},
    {"id": 3, "title": "Status cotes"}
]
@app.get("/lessons")
def get_lessons():
    return LESSONS