#!/bin/bash
# Simple curl test for Job Hunt API

echo "=========================================="
echo "Job Hunt API - cURL Test"
echo "=========================================="
echo ""
echo "Sending request to http://localhost:8000/api/job-search"
echo "This may take 30-120 seconds..."
echo ""

curl -X POST http://localhost:8000/api/job-search \
  -H "Content-Type: application/json" \
  -d '{
    "resume": "Data Scientist with 5 years of experience in Python, Machine Learning, Deep Learning, Natural Language Processing, Computer Vision, TensorFlow, PyTorch, and AI Agents",
    "num_jobs": 3
  }' | python -m json.tool

echo ""
echo "=========================================="
echo "Test Complete!"
echo "=========================================="

