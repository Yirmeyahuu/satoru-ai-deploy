from fastapi import APIRouter, Depends, HTTPException
from schemas.request_response import (
    SummarizationRequest,
    SummarizationResponse,
    QARequest,
    QAResponse,
    HealthCheckResponse,
    ErrorResponse
)
from services.ai_service import AIService
from api.dependencies import get_ai_service
from core.logging import logger
from core.config import settings

router = APIRouter(prefix=settings.API_PREFIX)

@router.post("/summarize", response_model=SummarizationResponse, tags=["Summarization"])
async def summarize_text(
    request: SummarizationRequest,
    ai_service: AIService = Depends(get_ai_service)
):
    """
    Summarize the provided text using the default summarization model.
    """
    try:
        logger.info(f"Received summarization request for text of length: {len(request.text)}")
        summary = ai_service.summarize_text(request.text)
        logger.info("Summarization completed successfully")
        return SummarizationResponse(summary=summary)
    except Exception as e:
        logger.error(f"Error during summarization: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Summarization failed: {str(e)}")


@router.post("/qa", response_model=QAResponse, tags=["Question Answering"])
async def answer_question(
    request: QARequest,
    ai_service: AIService = Depends(get_ai_service)
):
    """
    Answer a question based on the provided context.
    """
    try:
        logger.info(f"Received QA request - Question: {request.question[:50]}...")
        result = ai_service.answer_question(request.question, request.context)
        logger.info(f"QA completed - Answer: {result['answer']}, Score: {result['score']}")
        return QAResponse(answer=result['answer'], score=result['score'])
    except Exception as e:
        logger.error(f"Error during QA: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Question answering failed: {str(e)}")


@router.get("/health", response_model=HealthCheckResponse, tags=["Health"])
async def health_check():
    """
    Check the health status of the API service.
    """
    try:
        logger.info("Health check requested")
        return HealthCheckResponse(status="healthy", message="Service is running")
    except Exception as e:
        logger.error(f"Health check failed: {str(e)}")
        return HealthCheckResponse(status="unhealthy", message=str(e))