from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Model untuk input dari user
class AiRequest(BaseModel):
    user_name: str
    task: str

@app.post("/ask-ai")
def ask_ai(request: AiRequest):
    # Logika sederhana: Bayangkan ini adalah AI yang sedang "berpikir"
    response_text = f"Halo {request.user_name}, aku sudah menerima tugasmu: '{request.task}'. Sedang diproses ya!"
    
    return {
        "user": request.user_name,
        "processed_task": request.task,
        "ai_response": response_text
    }