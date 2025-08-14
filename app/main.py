from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, StreamingResponse
import os
from dotenv import load_dotenv
from .chat_model import ChatModel
import json
from fastapi.middleware.cors import CORSMiddleware

# Load environment variables
load_dotenv()

app = FastAPI()

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

chat_model = ChatModel()

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Configure templates
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request, "messages": []})

@app.post("/chat")
async def chat(request: Request, message: str = Form(...)):
    return templates.TemplateResponse("index.html", {
        "request": request,
        "messages": [{"role": "user", "content": message}]
    })

@app.get("/stream")
async def stream(message: str):
    async def generate():
        try:
            async for chunk in chat_model.generate_response_stream(message):
                if chunk:
                    # Ensure proper JSON escaping of special characters
                    yield f"data: {json.dumps({'content': chunk})}\n\n"
            # Send completion signal
            yield "data: {\"content\": \"\"}\ndata: [DONE]\n\n"
        except Exception as e:
            print(f"Streaming error: {e}")
            yield f"data: {json.dumps({'content': f'Error: {str(e)}'})}\n\n"
            yield "data: [DONE]\n\n"

    return StreamingResponse(
        generate(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no"  # Disable proxy buffering
        }
    )
