from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.routes import router as api_router
from core.config import settings
from core.logging import logger

app = FastAPI(
    title="Satoru AI Service",
    version="1.0.0",
    description="AI-powered summarization and question answering service",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json"
)

# Add CORS middleware - Allow all origins for HF Spaces
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for public API
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routes
app.include_router(api_router)

@app.get("/")
def read_root():
    logger.info("Root endpoint accessed")
    return {
        "message": "Welcome to the Satoru AI Service",
        "version": "1.0.0",
        "docs": "/docs",
        "endpoints": {
            "health": "/api/v1/health",
            "summarize": "/api/v1/summarize",
            "qa": "/api/v1/qa"
        }
    }

@app.on_event("startup")
async def startup_event():
    logger.info("Starting Satoru AI Service on Hugging Face Spaces...")
    logger.info(f"Environment: {settings.APP_ENV}")
    logger.info(f"Host: {settings.APP_HOST}:{settings.APP_PORT}")
    logger.info("Models will be downloaded on first request...")

@app.on_event("shutdown")
async def shutdown_event():
    logger.info("Shutting down Satoru AI Service...")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host=settings.APP_HOST,
        port=settings.APP_PORT,
        reload=settings.APP_ENV == "development"
    )