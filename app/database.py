from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
from datetime import datetime

# Database configuration
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./code_review.db")

# Create SQLAlchemy engine
engine = create_engine(DATABASE_URL, echo=True)

# Create SessionLocal class
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Create Base class
Base = declarative_base()

class CodeFile(Base):
    """Model for storing uploaded code files"""
    __tablename__ = "code_files"
    
    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String(255), nullable=False)
    file_content = Column(Text, nullable=False)
    file_size = Column(Integer)
    language = Column(String(50))
    uploaded_at = Column(DateTime, default=datetime.utcnow)

class ReviewReport(Base):
    """Model for storing code review reports"""
    __tablename__ = "review_reports"
    
    id = Column(Integer, primary_key=True, index=True)
    code_file_id = Column(Integer, nullable=False)
    overall_score = Column(Float)
    readability_score = Column(Float)
    modularity_score = Column(Float)
    bug_analysis_score = Column(Float)
    suggestions = Column(Text)
    detailed_analysis = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)

# Dependency to get database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
