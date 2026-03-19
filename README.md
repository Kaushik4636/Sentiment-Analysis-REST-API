# Sentiment Analysis Microservice (FastAPI) ⚡

A high-performance REST API built with FastAPI that provides real-time sentiment scoring for text-based input.

## 🚀 The Project
This microservice acts as a bridge between raw data and user applications. It demonstrates the ability to build a web server that processes logic and returns structured JSON data—the standard for modern web development.

## 🛠️ Tech Stack
- **Framework:** FastAPI
- **Server:** Uvicorn (ASGI)
- **Language:** Python 3.x
- **Standard:** OpenAPI (Swagger) Integration

## ⚙️ Features
- **RESTful Endpoint:** `GET /analyze` accepts text strings and returns a sentiment score.
- **Automated Docs:** Built-in interactive documentation via `/docs` (Swagger UI).
- **JSON Response:** Returns machine-readable data ready for Frontend integration.

## 📈 How to Run
1. Install: `pip install -r requirements.txt`
2. Start Server: `uvicorn app:app --reload`
3. Test: Visit `http://127.0.0.1:8000/docs` in your browser.
