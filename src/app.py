"""
Hugging Face Spaces entry point
This file is required for HF Spaces to recognize the application
"""
import os
import sys

# Fixed: Remove the extra 'src' from path
sys.path.insert(0, os.path.dirname(__file__))

# Import the FastAPI app from main.py in the root
from main import app

# This allows HF Spaces to run the app
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=7860)