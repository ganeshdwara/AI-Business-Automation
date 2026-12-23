
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import router

app = FastAPI(
    title="AI Multi-Agent Business Automation API",
    description="AI-powered business automation using Gemini, LangGraph, MCP and MongoDB.",
    version="1.0.0"
)

# Allow frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register API routes
app.include_router(router, prefix="/api")


@app.get("/")
def home():
    return {
        "message": "AI Multi-Agent Business Automation API is running!"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
