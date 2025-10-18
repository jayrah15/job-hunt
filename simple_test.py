"""
Simple test script for the Job Hunt API
Tests the job recommendations endpoint with sample data
"""
import requests
import json
import time
import sys
import io

# Fix Windows console encoding for emojis
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# Configuration
API_URL = "http://localhost:8000"

# Sample resume data
SAMPLE_RESUME = """
Data Scientist with 5 years of experience in:
- Python, R, and SQL
- Machine Learning (scikit-learn, XGBoost)
- Deep Learning (TensorFlow, PyTorch)
- Natural Language Processing
- Computer Vision
- AI Chatbots and AI Agents
- MLOps (Docker, Kubernetes, MLflow)
- Cloud platforms (AWS, GCP)
"""

def test_job_search():
    """Test the job search API endpoint"""
    print("=" * 80)
    print("JOB HUNT API - SIMPLE TEST")
    print("=" * 80)
    print()
    
    # Prepare request payload
    payload = {
        "resume": SAMPLE_RESUME,
        "num_jobs": 3  # Search for 3 jobs for faster testing
    }
    
    print("📝 Request Details:")
    print(f"   API URL: {API_URL}/api/job-search")
    print(f"   Resume: {SAMPLE_RESUME.strip()[:80]}...")
    print(f"   Number of jobs: {payload['num_jobs']}")
    print()
    
    print("🚀 Sending request...")
    print("⏳ This may take 30-120 seconds. Please wait...")
    print()
    
    start_time = time.time()
    
    try:
        # Make API request
        response = requests.post(
            f"{API_URL}/api/job-search",
            json=payload,
            timeout=180  # 3 minutes timeout
        )
        
        elapsed_time = time.time() - start_time
        
        # Check response status
        if response.status_code == 200:
            result = response.json()
            
            print("✅ SUCCESS!")
            print(f"⏱️  Completed in {elapsed_time:.2f} seconds")
            print()
            print("=" * 80)
            print("📊 RESULTS")
            print("=" * 80)
            print()
            
            # Display stats
            print("📈 Statistics:")
            print(f"   • Jobs Found: {result['total_jobs_found']}")
            print(f"   • Jobs Analyzed: {result['total_jobs_extracted']}")
            print(f"   • Recommended: {len(result['recommended_jobs'])}")
            print()
            
            # Display job links
            if result['apply_links']:
                print("-" * 80)
                print("🔗 Job Links Found:")
                print("-" * 80)
                for i, link in enumerate(result['apply_links'], 1):
                    print(f"{i}. {link}")
                print()
            
            # Display recommended jobs
            if result['recommended_jobs']:
                print("=" * 80)
                print("🌟 RECOMMENDED JOBS FOR YOU")
                print("=" * 80)
                print()
                for i, job in enumerate(result['recommended_jobs'], 1):
                    print(f"{i}. {job.get('job_title', 'N/A')}")
                    print(f"   💰 Compensation: {job.get('compensation', 'Not specified')}")
                    print(f"   🔗 Apply: {job.get('apply_link', 'N/A')}")
                    print()
            else:
                print("ℹ️  No job recommendations available")
                print()
            
            # Display detailed job info (if available)
            if result['extracted_jobs']:
                print("-" * 80)
                print("📋 Detailed Job Information:")
                print("-" * 80)
                print()
                for i, job in enumerate(result['extracted_jobs'], 1):
                    print(f"{i}. {job.get('job_title', 'N/A')}")
                    print(f"   🏢 Organization: {job.get('sub_division_of_organization', 'N/A')}")
                    print(f"   📍 Location: {job.get('location', 'Not specified')}")
                    print(f"   💰 Compensation: {job.get('compensation', 'Not specified')}")
                    if job.get('key_skills'):
                        print(f"   🎯 Skills: {', '.join(job.get('key_skills', []))}")
                    print(f"   🔗 Apply: {job.get('apply_link', 'N/A')}")
                    print()
            
            # Display raw JSON (optional)
            print("=" * 80)
            print("📄 Full JSON Response:")
            print("=" * 80)
            print(json.dumps(result, indent=2))
            print()
            
            return True
            
        else:
            print(f"❌ ERROR: HTTP {response.status_code}")
            print(f"Response: {response.text}")
            return False
            
    except requests.exceptions.Timeout:
        print("❌ ERROR: Request timed out")
        print("The job search is taking longer than expected (>3 minutes)")
        return False
        
    except requests.exceptions.ConnectionError:
        print("❌ ERROR: Could not connect to API")
        print(f"Make sure the API is running at {API_URL}")
        print("Run: python app.py")
        return False
        
    except Exception as e:
        print(f"❌ ERROR: {str(e)}")
        return False

def main():
    """Main function"""
    try:
        success = test_job_search()
        print("=" * 80)
        if success:
            print("✅ TEST PASSED!")
        else:
            print("❌ TEST FAILED!")
        print("=" * 80)
        
    except KeyboardInterrupt:
        print("\n\n⚠️  Test interrupted by user")
        print("=" * 80)

if __name__ == "__main__":
    main()

