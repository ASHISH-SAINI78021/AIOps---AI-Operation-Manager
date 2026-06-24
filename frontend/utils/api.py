import requests

BASE_URL = "http://localhost:8080/api/v1"

def get_order(order_id: str):
    try:
        r = requests.get(f"{BASE_URL}/orders/{order_id}", timeout=5)
        return r.json()
    except Exception as e:
        return {"success": False, "message": str(e)}

def create_ticket(user_id: str, title: str, description: str, category: str):
    try:
        r = requests.post(f"{BASE_URL}/ticket", json={
            "userId": user_id,
            "title": title,
            "description": description,
            "category": category
        }, timeout=5)
        return r.json()
    except Exception as e:
        return {"success": False, "message": str(e)}

def update_ticket(ticket_id: str, status: str, performed_by: str):
    try:
        r = requests.patch(f"{BASE_URL}/ticket/{ticket_id}", json={
            "id": ticket_id,
            "status": status,
            "performedBy": performed_by
        }, timeout=5)
        return r.json()
    except Exception as e:
        return {"success": False, "message": str(e)}

def create_refund(order_id: str, reason: str, amount: float):
    try:
        r = requests.post(f"{BASE_URL}/refund", json={
            "orderId": order_id,
            "reason": reason,
            "amount": amount
        }, timeout=5)
        return r.json()
    except Exception as e:
        return {"success": False, "message": str(e)}

def get_logs():
    try:
        r = requests.get(f"{BASE_URL}/logs", timeout=5)
        return r.json()
    except Exception as e:
        return {"success": False, "message": str(e)}

def get_all_tickets():
    try:
        r = requests.get(f"{BASE_URL}/tickets", timeout=5)
        return r.json()
    except Exception as e:
        return {"success": False, "message": str(e)}
