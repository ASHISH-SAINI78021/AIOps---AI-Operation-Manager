import requests
from dotenv import load_dotenv
from traces.log import add_trace
import os

load_dotenv(override=True)

BASE_URL = os.getenv("BACKEND_URL")

def createRefund(orderId: str, amount: float, reason: str) -> dict:
    """Create a refund in the system"""
    add_trace("Step: 01 -> create_refund_tool has been called", {"orderId": orderId, "amount": amount, "reason": reason})
    url = f"{BASE_URL}/refund"
    payload = {
        "orderId": orderId,
        "amount": amount,
        "reason": reason
    }
    add_trace("Step: 02 -> API Request", {"url": url, "payload": payload})
    response = requests.post(url, json=payload)
    add_trace("Step: 03 -> API Response", {"response": response.json()})
    if response.get("success"):
        add_trace("Step: 04 -> Refund Created Successfully", {"response": response.json()})
    else:
        add_trace("Step: 04 -> Refund Creation Failed", {"response": response.json()})
    # print(response)
    return response.json()

def getRefund(refundId: str) -> dict:
    """Get a refund from the system"""
    url = f"{BASE_URL}/refund/{refundId}"
    add_trace("Step: 01 -> get_refund_tool has been called", {"url": url})
    print("Tool has been called")
    response = requests.get(url)
    response_data = response.json()
    if response_data.get("success"):
        add_trace("Step: 03 -> Refund Fetched Successfully", {"response": response_data})
    else:
        add_trace("Step: 03 -> Refund Fetch Failed", {"response": response_data})
    print(response)
    return response_data

def get_refunds_by_user(userId: str) -> list:
    """Get all refunds for a specific user"""
    url = f"{BASE_URL}/refund/user/{userId}"
    add_trace("Step: 01 -> get_refunds_by_user called", {"url": url})
    response = requests.get(url)
    data = response.json()
    if data.get("success"):
        add_trace("Step: 02 -> Refunds fetched successfully", {"count": len(data.get("refunds", []))})
        return data.get("refunds", [])
    else:
        add_trace("Step: 02 -> Refunds fetch failed", {"response": data})
        return []

def updateRefund(refundId: str, status: str) -> dict:
    """Update a refund in the system"""
    url = f"{BASE_URL}/refunds/{refundId}"
    payload = {
        "status": status
    }
    add_trace("Step: 01 -> update_refund_tool has been called", {"url": url, "payload": payload})
    print("Tool has been called")
    response = requests.put(url, json=payload)
    response_data = response.json()
    add_trace("Step: 02 -> API Response", {"response": response_data})
    if response_data.get("success"):
        add_trace("Step: 03 -> Refund Updated Successfully", {"response": response_data})
    else:
        add_trace("Step: 03 -> Refund Update Failed", {"response": response_data})
    print(response)
    return response_data