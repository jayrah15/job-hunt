# 🔧 Troubleshooting Guide

## Common Errors and Solutions

### `json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)`

This error means the API received empty or invalid JSON. Here's how to fix it:

#### Possible Causes:

1. **Empty API Response**
   - OpenAI or Firecrawl returned empty response
   - Network timeout

2. **Invalid API Keys**
   - API keys expired or invalid
   - Rate limits exceeded

3. **Network Issues**
   - Can't reach external APIs
   - Firewall blocking requests

#### Solutions:

**Step 1: Check API is Running**
```bash
curl http://localhost:8000/health
```
Should return: `{"status":"healthy"}`

**Step 2: Check Environment Variables**
```bash
# On Windows PowerShell
$env:OPENAI_API_KEY
$env:FIRECRAWL_API_KEY

# Or check .env file
Get-Content .env
```

**Step 3: Test API Keys**

**OpenAI:**
```bash
curl https://api.openai.com/v1/models \
  -H "Authorization: Bearer YOUR_OPENAI_KEY"
```

**Firecrawl:**
```bash
curl -X POST https://api.firecrawl.dev/v1/scrape \
  -H "Authorization: Bearer YOUR_FIRECRAWL_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://example.com", "formats": ["markdown"]}'
```

**Step 4: Check Logs**

With improved error handling (just added), you'll now see:
```
Warning: Empty response from OpenAI
# or
JSON Decode Error: Expecting value...
Response content: [first 200 chars]
```

**Step 5: Verify API Credits**
- Check your OpenAI account has credits
- Check your Firecrawl account is active

---

## Other Common Issues

### Error: `ModuleNotFoundError: No module named 'requests'`

**Solution:**
```bash
# Activate virtual environment
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

---

### Error: `Could not connect to API`

**Solution:**
```bash
# Make sure API is running
python app.py

# Or with Docker
docker-compose up -d
```

---

### Error: `Port 8000 is already in use`

**Solution:**

**Windows:**
```powershell
# Find process using port 8000
netstat -ano | findstr :8000

# Kill process (replace PID)
taskkill /PID <PID> /F
```

**Linux/Mac:**
```bash
# Find and kill process
lsof -ti:8000 | xargs kill -9
```

---

### Error: `UnicodeEncodeError` (in tests)

**Solution:**
Already fixed in `simple_test.py` with UTF-8 encoding.

If you see this elsewhere:
```python
import sys
import io
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
```

---

### Error: Docker container won't start

**Solution:**
```bash
# Check logs
docker-compose logs -f

# Rebuild
docker-compose down
docker-compose up --build

# Check if port is available
netstat -ano | findstr :8000
```

---

### Error: `OPENAI_API_KEY` environment variable not set

**Solution:**

1. **Check `.env` file exists:**
   ```bash
   ls .env
   ```

2. **Verify format:**
   ```env
   OPENAI_API_KEY=sk-...
   FIRECRAWL_API_KEY=fc-...
   ```

3. **No spaces around `=`:**
   ```env
   # ✅ CORRECT
   OPENAI_API_KEY=sk-123

   # ❌ WRONG
   OPENAI_API_KEY = sk-123
   ```

4. **Restart application** after changing `.env`

---

## Debug Mode

### Enable Verbose Logging

Add to `job_service.py`:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Test Individual Components

**Test Firecrawl:**
```python
from job_service import scrape_jobs_page

result = scrape_jobs_page("https://example.com")
print(result)
```

**Test OpenAI:**
```python
from job_service import extract_job_links

links = extract_job_links("sample markdown content", num_jobs=3)
print(links)
```

---

## API Rate Limits

### OpenAI
- Free tier: Limited requests per minute
- Check: https://platform.openai.com/account/limits

### Firecrawl
- Free tier: Limited requests per month
- Check your Firecrawl dashboard

**Solution:** Wait a few minutes or upgrade plan

---

## Network Issues

### Proxy/Firewall

If behind corporate proxy:
```python
# In job_service.py
proxies = {
    'http': 'http://proxy:port',
    'https': 'http://proxy:port',
}

requests.post(url, proxies=proxies, ...)
```

### DNS Issues

Try using IP instead of domain, or check DNS settings.

---

## Getting Help

### 1. Check Logs
```bash
# Docker
docker-compose logs -f

# Local
# Check terminal output
```

### 2. Test Endpoints
```bash
# Health check
curl http://localhost:8000/health

# API docs
# Open: http://localhost:8000/docs
```

### 3. Minimal Test
```bash
python simple_test.py
```

### 4. Check API Status
- OpenAI Status: https://status.openai.com
- Firecrawl Status: Check their dashboard

---

## Quick Diagnostics

Run this to check everything:

```bash
# 1. Check if API is running
curl http://localhost:8000/health

# 2. Check environment variables
Get-Content .env

# 3. Check dependencies
pip list | grep -E "fastapi|openai|requests"

# 4. Check Docker
docker-compose ps

# 5. Check port
netstat -ano | findstr :8000
```

---

## Error Reference

| Error | Cause | Solution |
|-------|-------|----------|
| JSONDecodeError | Empty/invalid response | Check API keys, network |
| ModuleNotFoundError | Missing package | `pip install -r requirements.txt` |
| ConnectionError | API not running | Start with `python app.py` |
| Port in use | Port 8000 busy | Kill process or change port |
| Unauthorized | Invalid API key | Check `.env` file |
| Rate limit | Too many requests | Wait or upgrade plan |

---

## Still Having Issues?

1. **Check the logs** - Most errors show detailed info
2. **Test with simple_test.py** - Isolated test
3. **Verify API keys** - Make sure they're valid
4. **Check network** - Ensure you can reach external APIs
5. **Review documentation** - Check README.md and guides

---

## Quick Fixes Summary

```bash
# Restart everything
docker-compose down
docker-compose up -d --build

# Or locally
# Stop with Ctrl+C
python app.py

# Check health
curl http://localhost:8000/health

# Run test
python simple_test.py
```

Most issues are resolved by:
1. ✅ Verifying API keys
2. ✅ Restarting the service
3. ✅ Checking network connectivity
4. ✅ Ensuring dependencies are installed

