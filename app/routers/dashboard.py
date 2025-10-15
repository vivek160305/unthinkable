from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from sqlalchemy import desc

from app.database import get_db, CodeFile, ReviewReport
from app.models import ReviewSummary

router = APIRouter()

@router.get("/files", response_model=List[ReviewSummary])
async def get_uploaded_files(db: Session = Depends(get_db)):
    """Get all uploaded files with their review status"""
    
    files = db.query(CodeFile).order_by(desc(CodeFile.uploaded_at)).all()
    
    summaries = []
    for file in files:
        # Check if file has been reviewed
        report = db.query(ReviewReport).filter(ReviewReport.code_file_id == file.id).first()
        
        summaries.append(ReviewSummary(
            id=file.id,
            filename=file.filename,
            overall_score=report.overall_score if report else 0.0,
            created_at=report.created_at if report else file.uploaded_at,
            has_suggestions=bool(report and report.suggestions)
        ))
    
    return summaries

@router.get("/files/{file_id}")
async def get_file_details(file_id: int, db: Session = Depends(get_db)):
    """Get detailed information about a specific file"""
    
    file = db.query(CodeFile).filter(CodeFile.id == file_id).first()
    if not file:
        raise HTTPException(status_code=404, detail="File not found")
    
    report = db.query(ReviewReport).filter(ReviewReport.code_file_id == file_id).first()
    
    return {
        "file": {
            "id": file.id,
            "filename": file.filename,
            "language": file.language,
            "file_size": file.file_size,
            "uploaded_at": file.uploaded_at,
            "content": file.file_content
        },
        "report": {
            "id": report.id if report else None,
            "overall_score": report.overall_score if report else None,
            "readability_score": report.readability_score if report else None,
            "modularity_score": report.modularity_score if report else None,
            "bug_analysis_score": report.bug_analysis_score if report else None,
            "suggestions": eval(report.suggestions) if report and report.suggestions else [],
            "detailed_analysis": report.detailed_analysis if report else None,
            "created_at": report.created_at if report else None
        }
    }

@router.delete("/files/{file_id}")
async def delete_file(file_id: int, db: Session = Depends(get_db)):
    """Delete a file and its associated review"""
    
    file = db.query(CodeFile).filter(CodeFile.id == file_id).first()
    if not file:
        raise HTTPException(status_code=404, detail="File not found")
    
    # Delete associated review report
    db.query(ReviewReport).filter(ReviewReport.code_file_id == file_id).delete()
    
    # Delete file
    db.delete(file)
    db.commit()
    
    return {"message": "File deleted successfully"}

@router.get("/stats")
async def get_dashboard_stats(db: Session = Depends(get_db)):
    """Get dashboard statistics"""
    
    total_files = db.query(CodeFile).count()
    total_reviews = db.query(ReviewReport).count()
    
    # Calculate average scores
    avg_scores = db.query(
        db.func.avg(ReviewReport.overall_score).label('avg_overall'),
        db.func.avg(ReviewReport.readability_score).label('avg_readability'),
        db.func.avg(ReviewReport.modularity_score).label('avg_modularity'),
        db.func.avg(ReviewReport.bug_analysis_score).label('avg_bug_analysis')
    ).first()
    
    # Language distribution
    language_stats = db.query(
        CodeFile.language,
        db.func.count(CodeFile.id).label('count')
    ).group_by(CodeFile.language).all()
    
    return {
        "total_files": total_files,
        "total_reviews": total_reviews,
        "average_scores": {
            "overall": round(avg_scores.avg_overall or 0, 2),
            "readability": round(avg_scores.avg_readability or 0, 2),
            "modularity": round(avg_scores.avg_modularity or 0, 2),
            "bug_analysis": round(avg_scores.avg_bug_analysis or 0, 2)
        },
        "language_distribution": [
            {"language": lang or "unknown", "count": count}
            for lang, count in language_stats
        ]
    }
