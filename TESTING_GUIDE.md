# Testing Guide

## 🧪 Simple Test Files

I've created simple test files that make a single API call and display the results clearly.

## 📁 Test Files Available

### 1. **simple_test.py** (Recommended for Python)
Simple Python script that tests the job recommendations API.

**Usage:**
```bash
python simple_test.py
```

**What it does:**
- ✅ Makes one API call with sample resume
- ✅ Searches for 3 jobs (fast testing)
- ✅ Displays job links
- ✅ Shows recommended jobs
- ✅ Prints detailed job info
- ✅ Outputs full JSON response

**Sample output:**
```
================================================================================
JOB HUNT API - SIMPLE TEST
================================================================================

📝 Request Details:
   API URL: http://localhost:8000/api/job-search
   Resume: Data Scientist with 5 years of experience...
   Number of jobs: 3

🚀 Sending request...
⏳ This may take 30-120 seconds. Please wait...

✅ SUCCESS!
⏱️  Completed in 45.23 seconds

================================================================================
📊 RESULTS
================================================================================

📈 Statistics:
   • Jobs Found: 3
   • Jobs Analyzed: 3
   • Recommended: 3

--------------------------------------------------------------------------------
🔗 Job Links Found:
--------------------------------------------------------------------------------
1. https://www.google.com/careers/job1
2. https://www.google.com/careers/job2
3. https://www.google.com/careers/job3

================================================================================
🌟 RECOMMENDED JOBS FOR YOU
================================================================================

1. Senior Data Scientist
   💰 Compensation: $150k-$200k
   🔗 Apply: https://...
```

---

### 2. **test_curl.ps1** (For Windows PowerShell)
PowerShell script with colored output and formatted results.

**Usage:**
```powershell
.\test_curl.ps1
```

**Features:**
- ✅ Color-coded output
- ✅ Structured results display
- ✅ Error handling
- ✅ JSON formatting
- ✅ Windows-friendly

---

### 3. **test_curl.sh** (For Linux/Mac)
Bash script using curl command.

**Usage:**
```bash
chmod +x test_curl.sh
./test_curl.sh
```

**Features:**
- ✅ Pure curl command
- ✅ JSON formatting with Python
- ✅ Works on Linux/Mac/WSL

---

### 4. **test_api.py** (Full Test Suite)
Comprehensive test suite with multiple tests.

**Usage:**
```bash
python test_api.py
```

**What it does:**
- Tests health check endpoint
- Tests root endpoint
- Tests job search with detailed output
- Runs all tests in sequence

---

## 🚀 Quick Start

### Prerequisites
1. Make sure your API is running:
   ```bash
   python app.py
   ```

2. API should be accessible at: `http://localhost:8000`

### Run Simple Test (Recommended)

**Windows:**
```powershell
# Option 1: Python
python simple_test.py

# Option 2: PowerShell
.\test_curl.ps1
```

**Linux/Mac:**
```bash
# Option 1: Python
python simple_test.py

# Option 2: Bash
./test_curl.sh
```

---

## 📋 Sample curl Command

If you just want a quick curl command to copy-paste:

**Windows PowerShell:**
```powershell
$body = @{
    resume = "Data Scientist with Python, ML, and AI skills"
    num_jobs = 3
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:8000/api/job-search" `
    -Method Post `
    -Body $body `
    -ContentType "application/json"
```

**Linux/Mac/WSL:**
```bash
curl -X POST http://localhost:8000/api/job-search \
  -H "Content-Type: application/json" \
  -d '{
    "resume": "Data Scientist with Python, ML, and AI skills",
    "num_jobs": 3
  }'
```

---

## 🎯 What Gets Tested

All test scripts test the main endpoint:
- **POST** `/api/job-search`

**Request:**
```json
{
  "resume": "Your resume/skills here",
  "num_jobs": 3
}
```

**Response includes:**
- List of job links found
- Recommended jobs for you
- Detailed job information
- Statistics (jobs found, analyzed, recommended)

---

## ⏱️ Expected Timing

- **Request time**: 30-120 seconds
- **Faster with fewer jobs**: Use `num_jobs: 3` for testing
- **Slower with more jobs**: Up to 20 jobs supported

---

## 🐛 Troubleshooting

### Error: "Could not connect to API"
**Solution:**
```bash
# Make sure API is running
python app.py

# Check it's accessible
curl http://localhost:8000/health
```

### Error: "Request timed out"
**Solution:**
- This is normal for larger job counts
- Try with fewer jobs: `"num_jobs": 3`
- Wait a bit longer (up to 3 minutes)

### Error: "Module not found"
**Solution:**
```bash
# Activate virtual environment
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

# Install dependencies
pip install -r requirements.txt
```

---

## 📊 Customizing Tests

### Change Number of Jobs
Edit the test file and change:
```python
"num_jobs": 3  # Change to 5, 10, etc.
```

### Change Resume
Edit the `SAMPLE_RESUME` variable:
```python
SAMPLE_RESUME = """
Your custom resume text here
"""
```

### Change API URL
Edit the `API_URL` variable:
```python
API_URL = "http://localhost:8000"  # Change to your URL
```

---

## 🎉 Example Output

Running `simple_test.py` will show you:

1. **Request details** - What's being sent
2. **Progress indicator** - "Please wait..." message
3. **Success message** - With timing
4. **Statistics** - Jobs found, analyzed, recommended
5. **Job links** - All URLs found
6. **Recommended jobs** - Top matches with details
7. **Detailed info** - Full job information
8. **Raw JSON** - Complete API response

---

## 🔄 Quick Commands

```bash
# Run simple test
python simple_test.py

# Run full test suite
python test_api.py

# Test with PowerShell (Windows)
.\test_curl.ps1

# Test with Bash (Linux/Mac)
./test_curl.sh

# Quick health check
curl http://localhost:8000/health
```

---

## 📝 Summary

**Best for quick testing:**
- `simple_test.py` - Clean, simple, easy to read

**Best for Windows:**
- `test_curl.ps1` - Colored output, PowerShell-friendly

**Best for Linux/Mac:**
- `test_curl.sh` - Pure bash, no dependencies

**Best for comprehensive testing:**
- `test_api.py` - Tests multiple endpoints

---

Choose the test file that works best for your environment and run it to verify your API is working correctly! 🚀

