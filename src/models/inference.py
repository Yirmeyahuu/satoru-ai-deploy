from transformers import pipeline
from models.model_loader import ModelLoader
from core.config import settings
import torch

class SummarizationInference:
    def __init__(self, model_name: str = None):
        model_name = model_name or settings.DEFAULT_SUMMARIZATION_MODEL
        self.loader = ModelLoader.get_instance(model_name, task="summarization")
        self.pipeline = pipeline(
            "summarization",
            model=self.loader.get_model(),
            tokenizer=self.loader.get_tokenizer(),
            device=0 if torch.cuda.is_available() else -1
        )
    
    def summarize(self, text: str, max_length: int = None, min_length: int = None) -> str:
        max_length = max_length or settings.MAX_LENGTH
        min_length = min_length or settings.MIN_LENGTH
        
        result = self.pipeline(
            text,
            max_length=max_length,
            min_length=min_length,
            do_sample=False
        )
        
        return result[0]['summary_text']


class QAInference:
    def __init__(self, model_name: str = None):
        model_name = model_name or settings.DEFAULT_QA_MODEL
        self.loader = ModelLoader.get_instance(model_name, task="question-answering")
        self.pipeline = pipeline(
            "question-answering",
            model=self.loader.get_model(),
            tokenizer=self.loader.get_tokenizer(),
            device=0 if torch.cuda.is_available() else -1
        )
    
    def answer(self, question: str, context: str) -> dict:
        result = self.pipeline(question=question, context=context)
        return {
            "answer": result['answer'],
            "score": result['score']
        }