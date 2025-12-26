---
title: Satoru AI Service
emoji: 🤖
colorFrom: blue
colorTo: purple
sdk: docker
app_file: app.py
app_port: 7860
pinned: false
---

# Satoru AI Service

AI-powered summarization and question answering service using Hugging Face Transformers.

## Features
- Text Summarization using BART
- Question Answering using RoBERTa
- RESTful API with FastAPI
- Interactive API documentation

## API Endpoints
- `GET /` - Welcome page
- `GET /api/v1/health` - Health check
- `POST /api/v1/summarize` - Text summarization
- `POST /api/v1/qa` - Question answering

## Documentation
Visit `/docs` for interactive API documentation.