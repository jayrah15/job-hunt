# Usage Examples

## Starting the API Server

```bash
# Activate virtual environment
venv\Scripts\activate  # Windows
# or
source venv/bin/activate  # Linux/Mac

# Start the server
python app.py
```

The server will start at `http://localhost:8000`

## Example 1: Basic Job Search with Default Settings

```python
import requests

response = requests.post(
    "http://localhost:8000/api/job-search",
    json={
        "resume": "Data Scientist, skills: Python, Machine Learning, Deep Learning, AI"
    }
)

result = response.json()
print(f"Found {result['total_jobs_found']} jobs")
```

## Example 2: Custom Job Search URL

```python
import requests

response = requests.post(
    "http://localhost:8000/api/job-search",
    json={
        "resume": "Software Engineer with 3 years experience in React, Node.js, Python",
        "jobs_page_url": "https://www.google.com/about/careers/applications/jobs/results",
        "num_jobs": 10
    }
)

result = response.json()
```

## Example 3: Get Recommended Jobs

```python
import requests
import json

resume = """
Senior Data Scientist with 7 years of experience.
Skills: Python, TensorFlow, PyTorch, Machine Learning, Deep Learning, 
Natural Language Processing, Computer Vision, MLOps, AWS, Docker, Kubernetes
"""

response = requests.post(
    "http://localhost:8000/api/job-search",
    json={
        "resume": resume,
        "num_jobs": 8
    }
)

result = response.json()

# Display recommended jobs
print("Recommended Jobs:")
for job in result['recommended_jobs']:
    print(f"\n- {job['job_title']}")
    print(f"  Compensation: {job['compensation']}")
    print(f"  Apply: {job['apply_link']}")
```

## Example 4: Using cURL (Command Line)

### Basic request
```bash
curl -X POST "http://localhost:8000/api/job-search" \
  -H "Content-Type: application/json" \
  -d "{\"resume\": \"Data Scientist with Python and ML skills\", \"num_jobs\": 5}"
```

### Using a JSON file
```bash
curl -X POST "http://localhost:8000/api/job-search" \
  -H "Content-Type: application/json" \
  -d @test_request.json
```

## Example 5: Using PowerShell (Windows)

```powershell
$body = @{
    resume = "Data Scientist, skills: Python, ML, AI"
    num_jobs = 5
} | ConvertTo-Json

$response = Invoke-RestMethod -Uri "http://localhost:8000/api/job-search" `
    -Method Post `
    -Body $body `
    -ContentType "application/json"

$response.recommended_jobs | ForEach-Object {
    Write-Host "Job: $($_.job_title)"
    Write-Host "Compensation: $($_.compensation)"
    Write-Host "Apply: $($_.apply_link)"
    Write-Host "---"
}
```

## Example 6: Full Python Script with Error Handling

```python
import requests
import json

def search_jobs(resume, jobs_url=None, num_jobs=5):
    """
    Search for jobs and get recommendations
    """
    api_url = "http://localhost:8000/api/job-search"
    
    payload = {
        "resume": resume,
        "num_jobs": num_jobs
    }
    
    if jobs_url:
        payload["jobs_page_url"] = jobs_url
    
    try:
        print(f"Searching for {num_jobs} jobs...")
        response = requests.post(api_url, json=payload, timeout=180)
        response.raise_for_status()
        
        result = response.json()
        
        print(f"\n✅ Found {result['total_jobs_found']} jobs")
        print(f"✅ Extracted details for {result['total_jobs_extracted']} jobs")
        
        if result['recommended_jobs']:
            print(f"\n🎯 Top {len(result['recommended_jobs'])} Recommended Jobs:\n")
            for i, job in enumerate(result['recommended_jobs'], 1):
                print(f"{i}. {job['job_title']}")
                if job.get('compensation'):
                    print(f"   💰 {job['compensation']}")
                print(f"   🔗 {job['apply_link']}\n")
        else:
            print("\n⚠️ No recommendations available")
        
        return result
        
    except requests.exceptions.Timeout:
        print("❌ Request timed out")
    except requests.exceptions.RequestException as e:
        print(f"❌ Request failed: {e}")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    return None

# Example usage
if __name__ == "__main__":
    my_resume = """
    Data Scientist with 5 years of experience in:
    - Python, R, SQL
    - Machine Learning (scikit-learn, XGBoost)
    - Deep Learning (TensorFlow, PyTorch)
    - Natural Language Processing
    - Computer Vision
    - MLOps (Docker, Kubernetes, MLflow)
    - Cloud platforms (AWS, GCP)
    """
    
    result = search_jobs(my_resume, num_jobs=7)
    
    if result:
        # Save results to file
        with open('job_search_results.json', 'w') as f:
            json.dump(result, f, indent=2)
        print("\n💾 Results saved to job_search_results.json")
```

## Example 7: Run the Automated Test Suite

```bash
# Run the test script
python test_api.py
```

This will:
1. Test the health check endpoint
2. Test the root endpoint
3. Run a complete job search with 3 jobs
4. Display all results in a formatted way

## API Response Structure

```json
{
  "apply_links": [
    "https://example.com/job1",
    "https://example.com/job2"
  ],
  "extracted_jobs": [
    {
      "job_title": "Senior Data Scientist",
      "sub_division_of_organization": "Engineering",
      "key_skills": ["Python", "Machine Learning", "TensorFlow"],
      "compensation": "$150k-$200k",
      "location": "San Francisco, CA",
      "apply_link": "https://example.com/job1"
    }
  ],
  "recommended_jobs": [
    {
      "job_title": "Senior Data Scientist",
      "compensation": "$150k-$200k",
      "apply_link": "https://example.com/job1"
    }
  ],
  "total_jobs_found": 5,
  "total_jobs_extracted": 5
}
```

## Tips

1. **Detailed Resume**: Provide a detailed resume with skills, experience, and preferences for better recommendations
2. **Adjust num_jobs**: Start with fewer jobs (3-5) for faster testing, increase for production use
3. **Custom URLs**: You can use any job listing page URL that Firecrawl can scrape
4. **Timeout**: Job searches may take 30-120 seconds depending on num_jobs
5. **Rate Limits**: Be mindful of API rate limits for OpenAI and Firecrawl

## Accessing Documentation

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

These provide interactive API documentation where you can test endpoints directly in your browser!

