from fastapi import FastAPI, HTTPException, UploadFile, File, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.requests import Request
import uvicorn
import os
from dotenv import load_dotenv

from app.database import engine, Base
from app.routers import code_review, dashboard
from app.services.llm_service import LLMService

# Load environment variables
load_dotenv()

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Code Review Assistant",
    description="Automated code review using LLM analysis",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Include routers
app.include_router(code_review.router, prefix="/api/v1", tags=["code-review"])
app.include_router(dashboard.router, prefix="/api/v1", tags=["dashboard"])

# Initialize LLM service
llm_service = LLMService()

@app.get("/", response_class=HTMLResponse)
async def root(request: Request):
    """Serve the main dashboard"""
    templates = Jinja2Templates(directory="templates")
    return templates.TemplateResponse("dashboard.html", {"request": request})

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "code-review-assistant"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
