from models.inference import SummarizationInference, QAInference

class AIService:
    def __init__(self):
        self.summarizer = SummarizationInference()
        self.qa_system = QAInference()
    
    def summarize_text(self, text: str, max_length: int = None, min_length: int = None) -> str:
        return self.summarizer.summarize(text, max_length, min_length)
    
    def answer_question(self, question: str, context: str) -> dict:
        return self.qa_system.answer(question, context)