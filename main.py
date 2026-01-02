from fastapi import FastAPI, UploadFile, File
from weather_agent import get_weather
from document_agent import read_document, answer_from_doc
from meeting_agent import schedule_meeting
from db_agent import query_meetings

app = FastAPI()

@app.get("/weather")
def weather(city: str):
    return get_weather(city)

@app.post("/document")
def document(file: UploadFile = File(...), question: str = ""):
    text = read_document(file.file)
    ans = answer_from_doc(question, text)
    return ans if ans else "Not in document → Google search needed"

@app.get("/schedule")
def meeting(city: str):
    return schedule_meeting(city)

@app.get("/meetings")
def meetings(day: str):
    return query_meetings(day)
