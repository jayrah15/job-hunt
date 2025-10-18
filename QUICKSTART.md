# Quick Start Guide

## 🚀 Start the API in 3 Steps

### 1. Activate Virtual Environment
```bash
venv\Scripts\activate
```

### 2. Start the Server
```bash
python app.py
```

You should see:
```
INFO:     Started server process
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### 3. Test It!

**Option A: Open in Browser**
- Visit: http://localhost:8000/docs
- Click "POST /api/job-search"
- Click "Try it out"
- Modify the request body and click "Execute"

**Option B: Use Test Script**
```bash
python test_api.py
```

**Option C: Use curl**
```bash
curl -X POST http://localhost:8000/api/job-search -H "Content-Type: application/json" -d @test_request.json
```

**Option D: Use Python**
```python
import requests

response = requests.post(
    "http://localhost:8000/api/job-search",
    json={
        "resume": "Data Scientist, skills: Python, ML, AI",
        "num_jobs": 3
    }
)

print(response.json())
```

## 📝 Example API Call

```python
import requests

# Your resume
resume = """
Senior Data Scientist with 5 years of experience.
Skills: Python, Machine Learning, Deep Learning, TensorFlow, PyTorch
"""

# Make the request
response = requests.post(
    "http://localhost:8000/api/job-search",
    json={
        "resume": resume,
        "jobs_page_url": "https://www.google.com/about/careers/applications/jobs/results",
        "num_jobs": 5
    }
)

# Get results
result = response.json()

# Print recommended jobs
print(f"\nFound {result['total_jobs_found']} jobs\n")
print("Top Recommendations:")
for job in result['recommended_jobs']:
    print(f"- {job['job_title']}")
    print(f"  {job['compensation']}")
    print(f"  {job['apply_link']}\n")
```

## 🎯 What Can You Do?

### 1. Search Jobs with Your Resume
```json
{
  "resume": "Your resume here"
}
```
Uses default Google Careers URL and analyzes 5 jobs.

### 2. Search Custom Job Board
```json
{
  "resume": "Your resume here",
  "jobs_page_url": "https://custom-jobs-site.com/careers"
}
```

### 3. Adjust Number of Jobs
```json
{
  "resume": "Your resume here",
  "num_jobs": 10
}
```
Analyzes more jobs (1-20 range).

## 📚 Documentation

- **Interactive Docs**: http://localhost:8000/docs
- **Alternative Docs**: http://localhost:8000/redoc
- **Full Guide**: See README.md
- **Examples**: See USAGE_EXAMPLES.md

## ⚡ Quick Tips

1. **Start Small**: Use `num_jobs: 3` for faster testing
2. **Be Specific**: More detailed resume = better recommendations
3. **Wait Patiently**: Job search takes 30-120 seconds
4. **Check Docs**: Interactive docs at /docs are super helpful

## 🛑 Stop the Server

Press `Ctrl+C` in the terminal running the server.

## ❓ Need Help?

- Check SUMMARY.md for complete overview
- Check README.md for detailed setup
- Check USAGE_EXAMPLES.md for more examples
- Visit http://localhost:8000/docs for interactive API docs

That's it! You're ready to find jobs with AI! 🎉

