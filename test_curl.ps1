# Simple PowerShell test for Job Hunt API

Write-Host "==========================================" -ForegroundColor Cyan
Write-Host "Job Hunt API - PowerShell Test" -ForegroundColor Cyan
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Sending request to http://localhost:8000/api/job-search" -ForegroundColor Yellow
Write-Host "This may take 30-120 seconds..." -ForegroundColor Yellow
Write-Host ""

$body = @{
    resume = "Data Scientist with 5 years of experience in Python, Machine Learning, Deep Learning, Natural Language Processing, Computer Vision, TensorFlow, PyTorch, and AI Agents"
    num_jobs = 3
} | ConvertTo-Json

try {
    $response = Invoke-RestMethod -Uri "http://localhost:8000/api/job-search" `
        -Method Post `
        -Body $body `
        -ContentType "application/json" `
        -TimeoutSec 180

    Write-Host ""
    Write-Host "==========================================" -ForegroundColor Green
    Write-Host "SUCCESS!" -ForegroundColor Green
    Write-Host "==========================================" -ForegroundColor Green
    Write-Host ""
    
    Write-Host "📊 Statistics:" -ForegroundColor Cyan
    Write-Host "   • Jobs Found: $($response.total_jobs_found)"
    Write-Host "   • Jobs Analyzed: $($response.total_jobs_extracted)"
    Write-Host "   • Recommended: $($response.recommended_jobs.Count)"
    Write-Host ""
    
    if ($response.apply_links) {
        Write-Host "🔗 Job Links Found:" -ForegroundColor Cyan
        Write-Host "------------------------------------------"
        for ($i = 0; $i -lt $response.apply_links.Count; $i++) {
            Write-Host "$($i + 1). $($response.apply_links[$i])"
        }
        Write-Host ""
    }
    
    if ($response.recommended_jobs) {
        Write-Host "==========================================" -ForegroundColor Green
        Write-Host "🌟 RECOMMENDED JOBS FOR YOU" -ForegroundColor Green
        Write-Host "==========================================" -ForegroundColor Green
        Write-Host ""
        
        for ($i = 0; $i -lt $response.recommended_jobs.Count; $i++) {
            $job = $response.recommended_jobs[$i]
            Write-Host "$($i + 1). $($job.job_title)" -ForegroundColor Yellow
            Write-Host "   💰 Compensation: $($job.compensation)"
            Write-Host "   🔗 Apply: $($job.apply_link)"
            Write-Host ""
        }
    }
    
    if ($response.extracted_jobs) {
        Write-Host "------------------------------------------" -ForegroundColor Cyan
        Write-Host "📋 Detailed Job Information:" -ForegroundColor Cyan
        Write-Host "------------------------------------------"
        Write-Host ""
        
        for ($i = 0; $i -lt $response.extracted_jobs.Count; $i++) {
            $job = $response.extracted_jobs[$i]
            Write-Host "$($i + 1). $($job.job_title)" -ForegroundColor Yellow
            Write-Host "   🏢 Organization: $($job.sub_division_of_organization)"
            Write-Host "   📍 Location: $($job.location)"
            Write-Host "   💰 Compensation: $($job.compensation)"
            if ($job.key_skills) {
                Write-Host "   🎯 Skills: $($job.key_skills -join ', ')"
            }
            Write-Host "   🔗 Apply: $($job.apply_link)"
            Write-Host ""
        }
    }
    
    Write-Host "==========================================" -ForegroundColor Cyan
    Write-Host "📄 Full JSON Response:" -ForegroundColor Cyan
    Write-Host "==========================================" -ForegroundColor Cyan
    $response | ConvertTo-Json -Depth 10
    
    Write-Host ""
    Write-Host "==========================================" -ForegroundColor Green
    Write-Host "✅ TEST PASSED!" -ForegroundColor Green
    Write-Host "==========================================" -ForegroundColor Green
}
catch {
    Write-Host ""
    Write-Host "==========================================" -ForegroundColor Red
    Write-Host "❌ ERROR!" -ForegroundColor Red
    Write-Host "==========================================" -ForegroundColor Red
    Write-Host "Error: $($_.Exception.Message)" -ForegroundColor Red
    Write-Host ""
    Write-Host "Make sure the API is running at http://localhost:8000" -ForegroundColor Yellow
    Write-Host "Run: python app.py" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "==========================================" -ForegroundColor Red
    Write-Host "❌ TEST FAILED!" -ForegroundColor Red
    Write-Host "==========================================" -ForegroundColor Red
}

