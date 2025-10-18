"""
Simple test script for the Job Hunt API
"""
import requests
import json
import time
import sys
import io

# Fix Windows console encoding for emojis
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

API_URL = "https://job-hunt-production-1e65.up.railway.app"

def test_health_check():
    """Test the health check endpoint"""
    print("Testing health check endpoint...")
    response = requests.get(f"{API_URL}/health")
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}\n")
    return response.status_code == 200

def test_root_endpoint():
    """Test the root endpoint"""
    print("Testing root endpoint...")
    response = requests.get(f"{API_URL}/")
    print(f"Status: {response.status_code}")
    
    # Root endpoint returns HTML (web interface), not JSON
    if response.headers.get('content-type', '').startswith('text/html'):
        print(f"Response: HTML page (Web Interface) - {len(response.text)} bytes\n")
    else:
        try:
            print(f"Response: {json.dumps(response.json(), indent=2)}\n")
        except:
            print(f"Response: {response.text[:200]}...\n")
    
    return response.status_code == 200

def test_job_search(resume, jobs_page_url=None, num_jobs=3):
    """Test the job search endpoint"""
    print("Testing job search endpoint...")
    print(f"Resume: {resume[:50]}...")
    print(f"Jobs page URL: {jobs_page_url or 'Default (Google Careers)'}")
    print(f"Number of jobs: {num_jobs}\n")
    
    payload = {
        "resume": resume,
        "num_jobs": num_jobs
    }
    
    if jobs_page_url:
        payload["jobs_page_url"] = jobs_page_url
    
    print("Sending request... (this may take a minute)\n")
    start_time = time.time()
    
    try:
        response = requests.post(
            f"{API_URL}/api/job-search",
            json=payload,
            timeout=180  # 3 minutes timeout
        )
        
        elapsed_time = time.time() - start_time
        print(f"Request completed in {elapsed_time:.2f} seconds\n")
        
        if response.status_code == 200:
            result = response.json()
            print("=" * 80)
            print("RESULTS")
            print("=" * 80)
            print(f"\nTotal jobs found: {result['total_jobs_found']}")
            print(f"Total jobs extracted: {result['total_jobs_extracted']}")
            
            print("\n" + "-" * 80)
            print("JOB LINKS:")
            print("-" * 80)
            for i, link in enumerate(result['apply_links'], 1):
                print(f"{i}. {link}")
            
            if result['extracted_jobs']:
                print("\n" + "-" * 80)
                print("EXTRACTED JOB DETAILS:")
                print("-" * 80)
                for i, job in enumerate(result['extracted_jobs'], 1):
                    print(f"\n{i}. {job.get('job_title', 'N/A')}")
                    print(f"   Organization: {job.get('sub_division_of_organization', 'N/A')}")
                    print(f"   Location: {job.get('location', 'N/A')}")
                    print(f"   Compensation: {job.get('compensation', 'N/A')}")
                    print(f"   Skills: {', '.join(job.get('key_skills', []))}")
            
            if result['recommended_jobs']:
                print("\n" + "=" * 80)
                print("RECOMMENDED JOBS FOR YOU:")
                print("=" * 80)
                for i, job in enumerate(result['recommended_jobs'], 1):
                    print(f"\n{i}. {job.get('job_title', 'N/A')}")
                    print(f"   Compensation: {job.get('compensation', 'N/A')}")
                    print(f"   Apply: {job.get('apply_link', 'N/A')}")
            else:
                print("\nNo recommended jobs found.")
            
            print("\n" + "=" * 80)
            return True
        else:
            print(f"Error: {response.status_code}")
            print(f"Response: {response.text}")
            return False
            
    except requests.exceptions.Timeout:
        print("Request timed out. The job search is taking longer than expected.")
        return False
    except Exception as e:
        print(f"Error: {str(e)}")
        return False

def main():
    """Main test function"""
    print("=" * 80)
    print("JOB HUNT API TEST SUITE")
    print("=" * 80)
    print()
    
    # Test 1: Health check
    if not test_health_check():
        print("❌ Health check failed!")
        return
    print("✅ Health check passed!\n")
    
    # Test 2: Root endpoint
    if not test_root_endpoint():
        print("❌ Root endpoint failed!")
        return
    print("✅ Root endpoint passed!\n")
    
    # Test 3: Job search (minimal test with 3 jobs)
    resume = """
    Data Scientist with 5 years of experience in Python, Machine Learning, Deep Learning, 
    Natural Language Processing, Computer Vision, AI, Chatbot development, and AI Agents. 
    Proficient in TensorFlow, PyTorch, scikit-learn, and cloud platforms.
    """
    
    print("=" * 80)
    print("RUNNING JOB SEARCH TEST")
    print("=" * 80)
    print()
    
    if test_job_search(resume, num_jobs=3):
        print("\n✅ Job search test passed!")
    else:
        print("\n❌ Job search test failed!")

if __name__ == "__main__":
    main()

