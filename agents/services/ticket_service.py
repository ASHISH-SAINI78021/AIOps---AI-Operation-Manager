import requests
from dotenv import load_dotenv
from traces.log import add_trace
import os

load_dotenv()

BASE_URL = os.getenv("BACKEND_URL")

def createTicket(title: str, description: str, userId: str, category: str) -> dict:
    """Create a ticket in the system"""
    url = f"{BASE_URL}/ticket"
    payload = {
        "title": title,
        "description": description,
        "userId": userId,
        "category": category
    }
    add_trace("Step: 02 -> createTicket API has been called", {"url": url, "payload": payload})
    print("API has been called")
    response = requests.post(url, json=payload)
    response_data = response.json()
    if response_data.get("success"):
        add_trace("Step: 04 -> Ticket Created Successfully", {"response": response_data})
    else:
        add_trace("Step: 04 -> Ticket Creation Failed", {"response": response_data})
    print(response)
    return response_data

def get_tickets_by_user(userId: str) -> list:
    """Get all tickets for a specific user"""
    url = f"{BASE_URL}/tickets/user/{userId}"
    add_trace("Step: 01 -> get_tickets_by_user called", {"url": url})
    response = requests.get(url)
    data = response.json()
    if data.get("success"):
        add_trace("Step: 02 -> Tickets fetched successfully", {"count": len(data.get("tickets", []))})
        return data.get("tickets", [])
    else:
        add_trace("Step: 02 -> Tickets fetch failed", {"response": data})
        return []

def updateTicket(ticketId: str, status: str) -> dict:
    """Update a ticket in the system"""
    url = f"{BASE_URL}/ticket/{ticketId}"
    payload = {
        "status": status
    }
    add_trace("Step: 02 -> updateTicket API has been called", {"url": url, "payload": payload})
    print("API has been called")
    response = requests.put(url, json=payload)
    response_data = response.json()
    if response_data.get("success"):
        add_trace("Step: 04 -> Ticket Updated Successfully", {"response": response_data})
    else:
        add_trace("Step: 04 -> Ticket Update Failed", {"response": response_data})
    print(response)
    return response_data