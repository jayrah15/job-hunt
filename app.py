"""
FastAPI application for job hunting service
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from typing import Optional, List, Dict
import uvicorn
from job_service import process_job_search
import os

app = FastAPI(
    title="Job Hunt API",
    description="API for finding and recommending jobs based on resume",
    version="1.0.0"
)

# Add CORS middleware to allow requests from web browsers
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins - restrict in production
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)


class JobSearchRequest(BaseModel):
    """Request model for job search"""
    resume: str = Field(..., description="Resume text or skills description")
    jobs_page_url: Optional[str] = Field(
        default="https://www.google.com/about/careers/applications/jobs/results",
        description="URL of the jobs page to scrape"
    )
    num_jobs: Optional[int] = Field(
        default=5,
        ge=1,
        le=20,
        description="Number of jobs to analyze (1-20)"
    )


class JobSearchResponse(BaseModel):
    """Response model for job search"""
    apply_links: List[str] = Field(description="List of job application URLs")
    extracted_jobs: List[Dict] = Field(description="Detailed information about each job")
    recommended_jobs: List[Dict] = Field(description="Top recommended jobs based on resume")
    total_jobs_found: int = Field(description="Total number of jobs found")
    total_jobs_extracted: int = Field(description="Total number of jobs with extracted details")


@app.get("/")
def read_root():
    """Root endpoint - serves the web interface"""
    if os.path.exists("index.html"):
        return FileResponse("index.html")
    return {
        "message": "Welcome to Job Hunt API",
        "version": "1.0.0",
        "endpoints": {
            "/": "Web interface (or API information)",
            "/api": "API information",
            "/health": "Health check",
            "/api/job-search": "POST - Search and analyze jobs",
            "/docs": "API documentation (Swagger UI)",
            "/redoc": "API documentation (ReDoc)"
        }
    }


@app.get("/api")
def api_info():
    """API endpoint information"""
    return {
        "message": "Welcome to Job Hunt API",
        "version": "1.0.0",
        "endpoints": {
            "/": "Web interface",
            "/api": "API information",
            "/health": "Health check",
            "/api/job-search": "POST - Search and analyze jobs",
            "/docs": "API documentation (Swagger UI)",
            "/redoc": "API documentation (ReDoc)"
        }
    }


@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}


@app.post("/api/job-search", response_model=JobSearchResponse)
def search_jobs(request: JobSearchRequest):
    """
    Search for jobs and get recommendations based on resume
    
    Args:
        request: JobSearchRequest containing resume, jobs_page_url, and num_jobs
        
    Returns:
        JobSearchResponse with job links, extracted data, and recommendations
    """
    try:
        # Process the job search
        result = process_job_search(
            resume=request.resume,
            jobs_page_url=request.jobs_page_url,
            num_jobs=request.num_jobs
        )
        
        # Return structured response
        return JobSearchResponse(
            apply_links=result["apply_links"],
            extracted_jobs=result["extracted_jobs"],
            recommended_jobs=result["recommended_jobs"],
            total_jobs_found=len(result["apply_links"]),
            total_jobs_extracted=len(result["extracted_jobs"])
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An error occurred: {str(e)}")


if __name__ == "__main__":
    uvicorn.run(
        "app:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )

