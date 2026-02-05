import requests
from app.config import CALLBACK_URL

def send_callback(payload):
    try:
        requests.post(CALLBACK_URL, json=payload, timeout=5)
    except Exception:
        pass