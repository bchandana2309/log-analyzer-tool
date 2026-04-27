# 🔍 Log Analyzer Tool

A Python based DevOps tool that analyzes log files to identify errors, find the most repeated issues and filter by time range. Containerized with Docker and deployed via GitHub Actions CI/CD pipeline.

## 🚀 Features
- Find all errors in a log file
- Identify most repeated error
- Show top 3 errors with count
- Filter errors by time range

## 🛠️ Tech Stack
- Python 3.10
- Docker
- GitHub Actions CI/CD
- Docker Hub

## 📋 Usage

### Run locally:
\`\`\`bash
python analyzer.py sample.log
\`\`\`

### Run with Docker:
\`\`\`bash
docker pull YOUR-USERNAME/log-analyzer-tool:latest
docker run YOUR-USERNAME/log-analyzer-tool:latest
\`\`\`

### Run tests:
\`\`\`bash
pip install -r requirements.txt
pytest test_analyzer.py -v
\`\`\`

## ⚙️ CI/CD Pipeline
Every push triggers:
1. ✅ Automated tests
2. 🐳 Docker image build
3. 📦 Push to Docker Hub

## 👩‍💻 Author
Siri Chandana Bathini — DevOps Engineer