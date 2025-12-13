from pydantic import BaseModel
from typing import List

class Segment(BaseModel):
    speaker: str
    start_time: str
    end_time: str
    text: str
    emotion: str

class AnalysisResponse(BaseModel):
    segments: List[Segment]
