import requests
from dotenv import load_dotenv
from traces.log import add_trace
import os

load_dotenv(override=True)

BASE_URL = os.getenv("BACKEND_URL")

def log_message(message: str, data: dict) -> dict:
    """Log a message in the system"""
    url = f"{BASE_URL}/log"
    payload = {
        "message": message,
        "data": data
    }
    add_trace("Step: 02 -> log_message API has been called", {"url": url, "payload": payload})
    print("API has been called")
    response = requests.post(url, json=payload)
    response_data = response.json()
    if response_data.get("success"):
        add_trace("Step: 04 -> Logged Successfully", {"response": response_data})
    else:
        add_trace("Step: 04 -> Log Failed", {"response": response_data})
    print(response)
    return response_data

def get_logs() -> list:
    """Get all logs from the system"""
    url = f"{BASE_URL}/logs"
    add_trace("Step: 01 -> get_logs called", {"url": url})
    response = requests.get(url)
    data = response.json()
    if data.get("success"):
        add_trace("Step: 02 -> Logs fetched successfully", {"count": len(data.get("logs", []))})
        return data.get("logs", [])
    else:
        add_trace("Step: 02 -> Logs fetch failed", {"response": data})
        return []