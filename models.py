from pydantic import BaseModel
from typing import List

class NotesRequest(BaseModel):
    text: str

class ScheduleRequest(BaseModel):
    subjects: List[str]
    days_left: List[int]
    difficulty: List[int]
    hours_per_day: int

class TopicRequest(BaseModel):
    text: str
