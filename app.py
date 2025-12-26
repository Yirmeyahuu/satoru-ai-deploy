"""
Hugging Face Spaces entry point
This file is required for HF Spaces to recognize the application
"""
import sys
import os

# Add src directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

# Import the FastAPI app from main.py
from main import app

# Export the app so HF Spaces can find it
__all__ = ['app']