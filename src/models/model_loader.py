from transformers import AutoModelForSeq2SeqLM, AutoTokenizer, AutoModelForQuestionAnswering, pipeline
from core.config import settings
import torch
import os

class ModelLoader:
    _instances = {}
    
    def __init__(self, model_name: str, task: str = "summarization"):
        self.model_name = model_name
        self.task = task
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.cache_dir = settings.MODEL_CACHE_DIR
        
        os.makedirs(self.cache_dir, exist_ok=True)
        
        # Fixed: renamed method from ModelLoader to load_model
        self.model = self.load_model()
        self.tokenizer = self.load_tokenizer()

    @classmethod
    def get_instance(cls, model_name: str, task: str = "summarization"):
        key = f"{model_name}_{task}"
        if key not in cls._instances:
            cls._instances[key] = cls(model_name, task)
        return cls._instances[key]

    # Fixed: renamed from ModelLoader to load_model
    def load_model(self):
        if self.task == "summarization":
            model = AutoModelForSeq2SeqLM.from_pretrained(
                self.model_name,
                cache_dir=self.cache_dir
            )
        elif self.task == "question-answering":
            model = AutoModelForQuestionAnswering.from_pretrained(
                self.model_name,
                cache_dir=self.cache_dir
            )
        else:
            raise ValueError(f"Unsupported task: {self.task}")
        
        model.to(self.device)
        return model

    def load_tokenizer(self):
        tokenizer = AutoTokenizer.from_pretrained(
            self.model_name,
            cache_dir=self.cache_dir
        )
        return tokenizer

    def get_model(self):
        return self.model

    def get_tokenizer(self):
        return self.tokenizer