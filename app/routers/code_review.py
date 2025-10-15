from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List
import os

from app.database import get_db, CodeFile, ReviewReport
from app.models import CodeReviewRequest, CodeReviewResponse, FileUploadResponse
from app.services.llm_service import LLMService

router = APIRouter()
llm_service = LLMService()

@router.post("/upload", response_model=FileUploadResponse)
async def upload_code_file(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    """Upload a code file for review"""
    
    if not file.filename:
        raise HTTPException(status_code=400, detail="No file provided")
    
    # Read file content
    content = await file.read()
    content_str = content.decode('utf-8')
    
    # Detect language from file extension
    language = _detect_language(file.filename)
    
    # Save file to database
    db_file = CodeFile(
        filename=file.filename,
        file_content=content_str,
        file_size=len(content),
        language=language
    )
    db.add(db_file)
    db.commit()
    db.refresh(db_file)
    
    return FileUploadResponse(
        file_id=db_file.id,
        filename=file.filename,
        message="File uploaded successfully"
    )

@router.post("/review", response_model=CodeReviewResponse)
async def review_code(
    request: CodeReviewRequest,
    db: Session = Depends(get_db)
):
    """Review code content directly"""
    
    # Save file to database first
    db_file = CodeFile(
        filename=request.filename,
        file_content=request.content,
        file_size=len(request.content.encode('utf-8')),
        language=request.language
    )
    db.add(db_file)
    db.commit()
    db.refresh(db_file)
    
    # Perform LLM analysis
    analysis = llm_service.analyze_code(
        request.content,
        request.filename,
        request.language
    )
    
    # Save review report
    report = ReviewReport(
        code_file_id=db_file.id,
        overall_score=analysis.get("overall_score", 0.0),
        readability_score=analysis.get("readability_score", 0.0),
        modularity_score=analysis.get("modularity_score", 0.0),
        bug_analysis_score=analysis.get("bug_analysis_score", 0.0),
        suggestions=str(analysis.get("suggestions", [])),
        detailed_analysis=analysis.get("detailed_analysis", "")
    )
    db.add(report)
    db.commit()
    db.refresh(report)
    
    return CodeReviewResponse(
        id=report.id,
        overall_score=report.overall_score,
        readability_score=report.readability_score,
        modularity_score=report.modularity_score,
        bug_analysis_score=report.bug_analysis_score,
        suggestions=eval(report.suggestions) if report.suggestions else [],
        detailed_analysis=report.detailed_analysis,
        created_at=report.created_at
    )

@router.post("/review/{file_id}", response_model=CodeReviewResponse)
async def review_uploaded_file(
    file_id: int,
    db: Session = Depends(get_db)
):
    """Review an already uploaded file"""
    
    # Get file from database
    db_file = db.query(CodeFile).filter(CodeFile.id == file_id).first()
    if not db_file:
        raise HTTPException(status_code=404, detail="File not found")
    
    # Check if already reviewed
    existing_report = db.query(ReviewReport).filter(ReviewReport.code_file_id == file_id).first()
    if existing_report:
        return CodeReviewResponse(
            id=existing_report.id,
            overall_score=existing_report.overall_score,
            readability_score=existing_report.readability_score,
            modularity_score=existing_report.modularity_score,
            bug_analysis_score=existing_report.bug_analysis_score,
            suggestions=eval(existing_report.suggestions) if existing_report.suggestions else [],
            detailed_analysis=existing_report.detailed_analysis,
            created_at=existing_report.created_at
        )
    
    # Perform LLM analysis
    analysis = llm_service.analyze_code(
        db_file.file_content,
        db_file.filename,
        db_file.language
    )
    
    # Save review report
    report = ReviewReport(
        code_file_id=db_file.id,
        overall_score=analysis.get("overall_score", 0.0),
        readability_score=analysis.get("readability_score", 0.0),
        modularity_score=analysis.get("modularity_score", 0.0),
        bug_analysis_score=analysis.get("bug_analysis_score", 0.0),
        suggestions=str(analysis.get("suggestions", [])),
        detailed_analysis=analysis.get("detailed_analysis", "")
    )
    db.add(report)
    db.commit()
    db.refresh(report)
    
    return CodeReviewResponse(
        id=report.id,
        overall_score=report.overall_score,
        readability_score=report.readability_score,
        modularity_score=report.modularity_score,
        bug_analysis_score=report.bug_analysis_score,
        suggestions=eval(report.suggestions) if report.suggestions else [],
        detailed_analysis=report.detailed_analysis,
        created_at=report.created_at
    )

@router.get("/reports", response_model=List[CodeReviewResponse])
async def get_all_reports(db: Session = Depends(get_db)):
    """Get all review reports"""
    
    reports = db.query(ReviewReport).all()
    
    return [
        CodeReviewResponse(
            id=report.id,
            overall_score=report.overall_score,
            readability_score=report.readability_score,
            modularity_score=report.modularity_score,
            bug_analysis_score=report.bug_analysis_score,
            suggestions=eval(report.suggestions) if report.suggestions else [],
            detailed_analysis=report.detailed_analysis,
            created_at=report.created_at
        )
        for report in reports
    ]

def _detect_language(filename: str) -> str:
    """Detect programming language from file extension"""
    extension_map = {
        '.py': 'python',
        '.js': 'javascript',
        '.ts': 'typescript',
        '.java': 'java',
        '.cpp': 'cpp',
        '.c': 'c',
        '.cs': 'csharp',
        '.php': 'php',
        '.rb': 'ruby',
        '.go': 'go',
        '.rs': 'rust',
        '.swift': 'swift',
        '.kt': 'kotlin',
        '.scala': 'scala',
        '.r': 'r',
        '.m': 'matlab',
        '.sql': 'sql',
        '.html': 'html',
        '.css': 'css',
        '.scss': 'scss',
        '.sass': 'sass',
        '.xml': 'xml',
        '.json': 'json',
        '.yaml': 'yaml',
        '.yml': 'yaml',
        '.md': 'markdown',
        '.sh': 'bash',
        '.bat': 'batch',
        '.ps1': 'powershell'
    }
    
    _, ext = os.path.splitext(filename.lower())
    return extension_map.get(ext, 'unknown')
