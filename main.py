import os

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from agent import run_agent

app = FastAPI(title="Tushar Talking Agent", version="1.0.0")

# Set FRONTEND_ORIGIN on Render to your Streamlit app URL.
frontend_origin = os.getenv("FRONTEND_ORIGIN", "*")
allowed_origins = [origin.strip() for origin in frontend_origin.split(",") if origin.strip()]
app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins or ["*"],
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Content-Type", "Authorization"],
)


@app.get("/health")
async def health():
    return {"status": "ok", "service": "tushar-talking-agent"}


@app.post("/")
async def chat_with_bot(request: Request):
    try:
        data = await request.json()
        user_input = str(data.get("message", "")).strip()
        if not user_input:
            return JSONResponse(status_code=400, content={"response": "Please enter a message."})
        reply = run_agent(user_input)
        return {"response": reply}
    except Exception:
        # Keep internal exception details out of public responses.
        return JSONResponse(
            status_code=500,
            content={"response": "The scheduling service encountered an error. Please try again."},
        )
