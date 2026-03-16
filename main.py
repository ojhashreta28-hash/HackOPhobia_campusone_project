from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import google.generativeai as genai
from pydantic import BaseModel

app = FastAPI()

# --- THE KEY TO ACTIVATION: CORS ---
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Allows your frontend to connect
    allow_methods=["*"],
    allow_headers=["*"],
)

genai.configure(api_key="PASTE_YOUR_ACTUAL_KEY_HERE")
model = genai.GenerativeModel("gemini-1.5-flash")

class DoubtRequest(BaseModel):
    query: str
    subject: str

@app.post("/ai/solve-doubt")
async def solve_doubt(request: DoubtRequest):
    prompt = f"Student Question ({request.subject}): {request.query}"
    response = model.generate_content(prompt)
    return {"answer": response.text}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)