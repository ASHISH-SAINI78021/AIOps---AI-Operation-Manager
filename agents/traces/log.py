import json
import os

TRACE_FILE = os.path.join(os.path.dirname(__file__), "traces.json")

def _load_traces():
    if not os.path.exists(TRACE_FILE):
        return []
    try:
        with open(TRACE_FILE, "r") as f:
            return json.load(f)
    except Exception:
        return []

def _save_traces(traces):
    with open(TRACE_FILE, "w") as f:
        json.dump(traces, f, indent=4)

def add_trace(step, details):
    traces = _load_traces()
    traces.append({
        "step": step,
        "details": details
    })
    _save_traces(traces)

def get_traces():
    return _load_traces()

def clear_traces():
    _save_traces([])