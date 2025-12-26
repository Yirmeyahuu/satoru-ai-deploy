"""
Hugging Face Spaces entry point
This file is required for HF Spaces to recognize the application
"""
import sys
import os

# Add src directory to Python path so main.py can find its imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

# Now import the FastAPI app from main.py
from main import app

# This is what HF Spaces will use
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=7860)