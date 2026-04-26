# API Test Framework (pytest)

## 📌 Overview
This project tests the public API:
https://jsonplaceholder.typicode.com/posts

## 🛠 Tech Stack
- Python
- pytest
- requests
- logging

## 📂 Project Structure
- tests/ → test cases
- utils/ → reusable components (API client, logger)
- config/ → environment configs
- logs/ → daily log files

## ▶️ Setup Instructions

1Create virtual environment:
   python -m venv venv
   source venv/bin/activate   (Mac/Linux)
   venv\Scripts\activate      (Windows)

2Install dependencies:
   pip install -r requirements.txt

## ▶️ Run Tests
pytest

## 📊 Logging
- Logs are stored in `/logs`
- Log file created daily

## ✅ Test Coverage
- Get all posts
- Validate response structure
- Get post by ID
- Negative test (invalid ID)