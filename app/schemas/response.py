from pydantic import BaseModel
from typing import List

class CategoryScore(BaseModel):
    category: str
    weight: int
    score: float
    comments: str

class AnalysisResponse(BaseModel):
    context: str
    evaluated_role: str
    overall_score: float
    category_scores: List[CategoryScore]
    strengths: str
    weaknesses: str
    improvements: str
    final_remarks: str
