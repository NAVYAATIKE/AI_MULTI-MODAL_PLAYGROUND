from fastapi import FastAPI
from pydantic import BaseModel
import time

from services.groq_service import generate_groq
from services.google_service import generate_google  # your Google model service

app = FastAPI()

class PromptRequest(BaseModel):
    prompt: str
    model: str


@app.get("/")
def home():
    return {"message": "AI Multi Model Playground API Running"}


@app.post("/generate")
def generate_response(data: PromptRequest):

    prompt = data.prompt
    model = data.model

    start_total = time.time()

    
    if model == "groq":
        start = time.time()
        answer = generate_groq(prompt)
        response_time = round(time.time() - start, 2)
        return {"model": "groq", "response": answer, "response_time": response_time}

    
    elif model == "google":
        start = time.time()
        answer = generate_google(prompt)
        response_time = round(time.time() - start, 2)
        return {"model": "google", "response": answer, "response_time": response_time}

    
    elif model == "all":
     
        start_groq = time.time()
        groq_answer = generate_groq(prompt)
        groq_time = round(time.time() - start_groq, 2)

      
        start_google = time.time()
        google_answer = generate_google(prompt)
        google_time = round(time.time() - start_google, 2)

        return {
            "groq": {"response": groq_answer, "response_time": groq_time},
            "google": {"response": google_answer, "response_time": google_time}
        }

    else:
        return {"response": "Invalid model selected"}