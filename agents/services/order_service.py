import requests
from dotenv import load_dotenv
from traces.log import add_trace
import os

load_dotenv(override=True)

BASE_URL = os.getenv("BACKEND_URL")

def create_order_tool(title: str, description: str, userId: str, category: str) -> dict:
    """Create an order in the system"""
    add_trace("Step: 01 -> create_order_tool has been called", {"title": title, "description": description, "userId": userId, "category": category})
    url = f"{BASE_URL}/orders"
    payload = {
        "title": title,
        "description": description,
        "userId": userId,
        "category": category
    }
    response = requests.post(url, json=payload)
    return response.json()

def getOrder(orderId: str) -> dict:
    """Get an order from the system"""
    url = f"{BASE_URL}/orders/{orderId}"
    add_trace("Step: 01 -> get_order_tool has been called", {"url": url})
    print("Tool has been called")
    response = requests.get(url)
    response_data = response.json()
    if response_data.get("success"):
        add_trace("Step: 03 -> Order Fetched Successfully", {"response": response_data})
    else:
        add_trace("Step: 03 -> Order Fetch Failed", {"response": response_data})
    print(response)
    return response_data

def get_orders_by_user(userId: str) -> list:
    """Get all orders for a specific user"""
    url = f"{BASE_URL}/orders/user/{userId}"
    add_trace("Step: 01 -> get_orders_by_user called", {"url": url})
    response = requests.get(url)
    data = response.json()
    if data.get("success"):
        add_trace("Step: 02 -> Orders fetched successfully", {"count": len(data.get("orders", []))})
        return data.get("orders", [])
    else:
        add_trace("Step: 02 -> Orders fetch failed", {"response": data})
        return []

def updateOrder(orderId: str, status: str) -> dict:
    """Update an order in the system"""
    url = f"{BASE_URL}/orders/{orderId}"
    payload = {
        "status": status
    }
    add_trace("Step: 01 -> update_order_tool has been called", {"url": url, "payload": payload})
    print("Tool has been called")
    response = requests.put(url, json=payload)
    response_data = response.json()
    if response_data.get("success"):
        add_trace("Step: 03 -> Order Updated Successfully", {"response": response_data})
    else:
        add_trace("Step: 03 -> Order Update Failed", {"response": response_data})
    print(response)
    return response_data