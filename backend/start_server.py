#!/usr/bin/env python
import sys
import os

# Add virtual environment to the beginning of sys.path
venv_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'venv', 'Lib', 'site-packages')
sys.path.insert(0, venv_path)

# Now import and run uvicorn
import uvicorn

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)