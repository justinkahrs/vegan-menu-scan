#!/bin/bash
python3 -m venv venv
source venv/bin/activate
pip install -r backend/requirements.txt
playwright install chromium
echo "Environment setup complete. Activate with 'source venv/bin/activate'"
