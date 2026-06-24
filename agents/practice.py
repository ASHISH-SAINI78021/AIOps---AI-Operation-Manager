# test_tools.py

from pprint import pprint

# Import your actual functions

from tools.order_tool import get_order_data
from tools.refund_tool import get_refund_data
from tools.ticket_tool import get_ticket_data

USER_ID = "6a365556c9c3f1eb736da13a"

def test_order_tool():
print("\n" + "=" * 50)
print("TESTING ORDER TOOL")
print("=" * 50)

```
try:
    result = get_order_data(USER_ID)

    print(f"Orders Found: {len(result)}")
    pprint(result)

    print("\n✅ ORDER TOOL PASSED")

except Exception as e:
    print(f"\n❌ ORDER TOOL FAILED")
    print(e)
```

def test_refund_tool():
print("\n" + "=" * 50)
print("TESTING REFUND TOOL")
print("=" * 50)

```
try:
    result = get_refund_data(USER_ID)

    print(f"Refunds Found: {len(result)}")
    pprint(result)

    print("\n✅ REFUND TOOL PASSED")

except Exception as e:
    print(f"\n❌ REFUND TOOL FAILED")
    print(e)
```

def test_ticket_tool():
print("\n" + "=" * 50)
print("TESTING TICKET TOOL")
print("=" * 50)

```
try:
    result = get_ticket_data(USER_ID)

    print(f"Tickets Found: {len(result)}")
    pprint(result)

    print("\n✅ TICKET TOOL PASSED")

except Exception as e:
    print(f"\n❌ TICKET TOOL FAILED")
    print(e)
```

if **name** == "**main**":
test_order_tool()
test_refund_tool()
test_ticket_tool()
print("\n🎉 ALL TESTS COMPLETED")
