from fastapi import FastAPI
from models import NotesRequest, ScheduleRequest, TopicRequest
from llm_service import summarize_notes, extract_topics, predict_topics
from scheduler import generate_schedule

app = FastAPI()

@app.get("/")
def root():
    return {"msg": "AI Study Assistant running 🚀"}


@app.post("/summarize")
def summarize(req: NotesRequest):
    result = summarize_notes(req.text)
    return {"result": result}


@app.post("/extract-topics")
def topics(req: TopicRequest):
    result = extract_topics(req.text)
    return {"topics": result}


@app.post("/predict-topics")
def predict(req: TopicRequest):
    result = predict_topics(req.text)
    return {"predictions": result}


@app.post("/schedule")
def schedule(req: ScheduleRequest):
    result = generate_schedule(
        req.subjects,
        req.days_left,
        req.difficulty,
        req.hours_per_day
    )
    return {"schedule": result}
