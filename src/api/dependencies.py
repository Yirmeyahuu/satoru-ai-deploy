from services.ai_service import AIService

# Create a single instance
_ai_service_instance = None

def get_ai_service() -> AIService:
    """
    Dependency injection for AIService.
    Returns a singleton instance of AIService.
    """
    global _ai_service_instance
    if _ai_service_instance is None:
        _ai_service_instance = AIService()
    return _ai_service_instance