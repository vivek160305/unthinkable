from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class CodeReviewRequest(BaseModel):
    """Request model for code review"""
    filename: str
    content: str
    language: Optional[str] = None

class CodeReviewResponse(BaseModel):
    """Response model for code review"""
    id: int
    overall_score: float
    readability_score: float
    modularity_score: float
    bug_analysis_score: float
    suggestions: List[str]
    detailed_analysis: str
    created_at: datetime

class FileUploadResponse(BaseModel):
    """Response model for file upload"""
    file_id: int
    filename: str
    message: str
    review_id: Optional[int] = None

class ReviewSummary(BaseModel):
    """Summary model for dashboard display"""
    id: int
    filename: str
    overall_score: float
    created_at: datetime
    has_suggestions: bool
