"""
Job hunting service module with core functionality
"""
import os
import requests
import json
from typing import List, Dict, Optional
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
load_dotenv()

# Initialize clients
firecrawl_api_key = os.getenv("FIRECRAWL_API_KEY")
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def scrape_jobs_page(jobs_page_url: str) -> Optional[str]:
    """
    Scrape the jobs page using Firecrawl API
    
    Args:
        jobs_page_url: URL of the jobs page to scrape
        
    Returns:
        Markdown content of the scraped page or None if failed
    """
    try:
        response = requests.post(
            "https://api.firecrawl.dev/v1/scrape",
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {firecrawl_api_key}"
            },
            json={
                "url": jobs_page_url,
                "formats": ["markdown"]
            },
            timeout=30  # 30 second timeout
        )
        
        if response.status_code == 200:
            try:
                result = response.json()
            except json.JSONDecodeError as e:
                raise Exception(f"Invalid JSON response from Firecrawl: {str(e)}, Response: {response.text[:200]}")
            
            if result.get('success'):
                return result['data']['markdown']
            else:
                raise Exception(f"Failed to scrape: {result.get('message', 'Unknown error')}")
        else:
            raise Exception(f"Error {response.status_code}: {response.text[:500]}")
                
    except Exception as e:
        raise Exception(f"An error occurred while scraping: {str(e)}")


def extract_job_links(html_content: str, num_jobs: int = 5) -> List[str]:
    """
    Extract job application links from HTML content using GPT-4o-mini
    
    Args:
        html_content: Markdown content of the jobs page
        num_jobs: Number of job links to extract
        
    Returns:
        List of job application URLs
    """
    prompt = f"""
    Extract up to {num_jobs} job application links from the given markdown content.
    Return the result as a JSON object with a single key 'apply_links' containing an array of strings (the links).
    The output should be a valid JSON object, with no additional text.
    Do not include any JSON markdown formatting or code block indicators.
    Provide only the raw JSON object as the response.

    Example of the expected format:
    {{"apply_links": ["https://example.com/job1", "https://example.com/job2", ...]}}

    Markdown content:
    {html_content[:100000]}
    """
    
    try:
        completion = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            response_format={"type": "json_object"}
        )
        
        if completion.choices:
            response_content = completion.choices[0].message.content.strip()
            
            # Check if response is empty
            if not response_content:
                print("Warning: Empty response from OpenAI")
                return []
            
            # Remove markdown code blocks if present
            if response_content.startswith("```"):
                lines = response_content.split('\n')
                response_content = '\n'.join(lines[1:-1]) if len(lines) > 2 else response_content
                response_content = response_content.replace("```json", "").replace("```", "").strip()
            
            # Validate JSON before parsing
            if not response_content:
                print("Warning: Empty response after cleaning")
                return []
            
            try:
                result = json.loads(response_content)
                return result.get('apply_links', [])
            except json.JSONDecodeError as je:
                print(f"JSON Decode Error: {je}")
                print(f"Response content: {response_content[:200]}")
                return []
        else:
            return []
            
    except json.JSONDecodeError as e:
        print(f"JSON parsing error in extract_job_links: {str(e)}")
        return []
    except Exception as e:
        print(f"Error in extract_job_links: {str(e)}")
        raise Exception(f"An error occurred during link extraction: {str(e)}")


def extract_job_details(job_url: str) -> Optional[Dict]:
    """
    Extract detailed information about a specific job
    
    Args:
        job_url: URL of the job posting
        
    Returns:
        Dictionary containing job details or None if failed
    """
    try:
        response = requests.post(
            "https://api.firecrawl.dev/v1/scrape",
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {firecrawl_api_key}"
            },
            json={
                "url": job_url,
                "formats": ["extract"],
                "actions": [{
                    "type": "click",
                    "selector": "#job-overview"
                }],
                "extract": {
                    "schema": {
                        "type": "object",
                        "properties": {
                            "job_title": {"type": "string"},
                            "sub_division_of_organization": {"type": "string"},
                            "key_skills": {"type": "array", "items": {"type": "string"}},
                            "compensation": {"type": "string"},
                            "location": {"type": "string"},
                            "apply_link": {"type": "string"}
                        },
                        "required": ["job_title", "sub_division_of_organization", "key_skills", "compensation", "location", "apply_link"]
                    }
                }
            },
            timeout=30  # 30 second timeout
        )
        
        if response.status_code == 200:
            try:
                result = response.json()
            except json.JSONDecodeError as e:
                print(f"JSON decode error for job {job_url}: {str(e)}")
                print(f"Response text: {response.text[:200]}")
                return None
            except Exception as e:
                print(f"Error parsing response for job {job_url}: {str(e)}")
                return None
                
            if result.get('success'):
                return result['data']['extract']
        return None
        
    except requests.exceptions.JSONDecodeError as e:
        print(f"Requests JSON decode error for job {job_url}: {str(e)}")
        return None
    except Exception as e:
        # Silently fail for individual job extractions
        print(f"Error extracting job details for {job_url}: {str(e)}")
        return None


def get_recommended_jobs(resume: str, job_listings: List[Dict], top_n: int = 3) -> List[Dict]:
    """
    Use GPT-4o-mini to recommend jobs based on resume and job listings
    
    Args:
        resume: Resume text
        job_listings: List of job details
        top_n: Number of top jobs to recommend
        
    Returns:
        List of recommended jobs
    """
    prompt = f"""
Please analyze the resume and job listings, and return a JSON object with a "recommended_jobs" key containing an array of the top {top_n} roles that best fit the candidate's experience and skills. Include only the job title, compensation, and apply link for each recommended role. The output should be a valid JSON object in the following format, with no additional text:

{{
  "recommended_jobs": [
    {{
      "job_title": "Job Title",
      "compensation": "Compensation (if available, otherwise empty string)",
      "apply_link": "Application URL"
    }}
  ]
}}

Based on the following resume:
{resume}

And the following job listings:
{json.dumps(job_listings, indent=2)}
"""
    
    try:
        completion = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            response_format={"type": "json_object"}
        )
        
        response_content = completion.choices[0].message.content.strip()
        
        # Remove markdown code blocks if present
        if response_content.startswith("```"):
            lines = response_content.split('\n')
            response_content = '\n'.join(lines[1:-1]) if len(lines) > 2 else response_content
            response_content = response_content.replace("```json", "").replace("```", "").strip()
        
        result = json.loads(response_content)
        return result.get('recommended_jobs', [])
        
    except Exception as e:
        raise Exception(f"An error occurred during job recommendation: {str(e)}")


def process_job_search(resume: str, jobs_page_url: str, num_jobs: int = 5) -> Dict:
    """
    Main function to process job search from start to finish
    
    Args:
        resume: Resume text
        jobs_page_url: URL of the jobs page
        num_jobs: Number of jobs to analyze
        
    Returns:
        Dictionary containing job links, extracted data, and recommendations
    """
    # Step 1: Scrape the jobs page
    html_content = scrape_jobs_page(jobs_page_url)
    
    # Step 2: Extract job links
    apply_links = extract_job_links(html_content, num_jobs)
    
    # Step 3: Extract details for each job
    extracted_data = []
    for link in apply_links:
        job_details = extract_job_details(link)
        if job_details:
            extracted_data.append(job_details)
    
    # Step 4: Get recommended jobs
    recommended_jobs = get_recommended_jobs(resume, extracted_data, top_n=min(3, len(extracted_data)))
    
    return {
        "apply_links": apply_links,
        "extracted_jobs": extracted_data,
        "recommended_jobs": recommended_jobs
    }

