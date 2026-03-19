from fastapi import FastAPI
import random

# 1. Create the App instance (The "Waiter")
app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to the Sentiment Analysis API!"}

@app.get("/analyze")
def analyze_sentiment(text: str):
    """
    This is the 'Endpoint'. 
    When someone sends text here, we analyze it.
    """
    # Simple logic for learning (Real AI would use a model here)
    positive_words = ['good', 'great', 'excellent', 'happy', 'love']
    negative_words = ['bad', 'sad', 'terrible', 'hate', 'poor']
    
    score = 0
    words = text.lower().split()
    
    for word in words:
        if word in positive_words:
            score += 1
        elif word in negative_words:
            score -= 1
            
    result = "Positive" if score >= 0 else "Negative"
    
    return {
        "input_text": text,
        "sentiment": result,
        "score": score
    }