# Job Hunt API

A FastAPI application that scrapes job listings, analyzes them, and provides personalized job recommendations based on your resume using GPT-4o-mini.

## Features

- 🔍 Scrapes job listings from any jobs page
- 🤖 Uses GPT-4o-mini for intelligent job analysis
- 📊 Extracts detailed job information
- 🎯 Provides personalized job recommendations based on your resume
- 🚀 Fast and efficient FastAPI backend
- 📝 Fully documented API with automatic OpenAPI/Swagger docs

## Installation

1. Clone the repository or navigate to the project directory

2. Create and activate a virtual environment:
```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On Linux/Mac
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the project root with your API keys:
```env
OPENAI_API_KEY=your_openai_api_key_here
FIRECRAWL_API_KEY=your_firecrawl_api_key_here
```

## Running the API

Start the FastAPI server:
```bash
python app.py
```

Or use uvicorn directly:
```bash
uvicorn app:app --reload
```

The API will be available at `http://localhost:8000`

## API Documentation

Once the server is running, visit:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## API Endpoints

### `GET /`
Returns API information and available endpoints.

### `GET /health`
Health check endpoint.

### `POST /api/job-search`
Main endpoint for job search and recommendations.

**Request Body:**
```json
{
  "resume": "Data Scientist, skills: Python, Machine Learning, Deep Learning, AI",
  "jobs_page_url": "https://www.google.com/about/careers/applications/jobs/results",
  "num_jobs": 5
}
```

**Parameters:**
- `resume` (required): Your resume text or skills description
- `jobs_page_url` (optional): URL of the jobs page to scrape. Default: Google Careers
- `num_jobs` (optional): Number of jobs to analyze (1-20). Default: 5

**Response:**
```json
{
  "apply_links": ["url1", "url2", ...],
  "extracted_jobs": [
    {
      "job_title": "Software Engineer",
      "sub_division_of_organization": "Engineering",
      "key_skills": ["Python", "Machine Learning"],
      "compensation": "$120k-$180k",
      "location": "Remote",
      "apply_link": "https://..."
    }
  ],
  "recommended_jobs": [
    {
      "job_title": "Data Scientist",
      "compensation": "$150k-$200k",
      "apply_link": "https://..."
    }
  ],
  "total_jobs_found": 5,
  "total_jobs_extracted": 5
}
```

## Usage Examples

### Using cURL

```bash
curl -X POST "http://localhost:8000/api/job-search" \
  -H "Content-Type: application/json" \
  -d '{
    "resume": "Data Scientist with 5 years of experience in Python, ML, and AI",
    "num_jobs": 5
  }'
```

### Using Python requests

```python
import requests

response = requests.post(
    "http://localhost:8000/api/job-search",
    json={
        "resume": "Data Scientist with 5 years of experience in Python, ML, and AI",
        "jobs_page_url": "https://www.google.com/about/careers/applications/jobs/results",
        "num_jobs": 5
    }
)

result = response.json()
print(f"Found {result['total_jobs_found']} jobs")
print(f"Recommended jobs: {result['recommended_jobs']}")
```

### Using the test file

```bash
curl -X POST "http://localhost:8000/api/job-search" \
  -H "Content-Type: application/json" \
  -d @test_request.json
```

## Project Structure

```
job-hunt/
├── app.py                  # FastAPI application (main entry point)
├── job_service.py          # Core job hunting logic
├── job_agent.py            # Original script (kept for reference)
├── requirements.txt        # Python dependencies
├── .env                    # Environment variables (API keys)
├── test_request.json       # Sample API request
└── README.md              # This file
```

## Environment Variables

- `OPENAI_API_KEY`: Your OpenAI API key for GPT-4o-mini
- `FIRECRAWL_API_KEY`: Your Firecrawl API key for web scraping

## Technologies Used

- **FastAPI**: Modern, fast web framework for building APIs
- **OpenAI GPT-4o-mini**: AI model for job analysis and recommendations
- **Firecrawl**: Web scraping service for extracting job data
- **Pydantic**: Data validation using Python type annotations
- **Uvicorn**: ASGI server for running FastAPI

## Notes

- The default jobs page is Google Careers, but you can pass any job listing URL
- The number of jobs analyzed can be adjusted from 1 to 20
- Job extraction may take some time depending on the number of jobs
- Some jobs may not have complete information if the page structure is different

## License

MIT License

