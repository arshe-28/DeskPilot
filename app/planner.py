import json
from .config import MAX_ACTIONS
from .model_client import request_plan

SYSTEM_PROMPT = """You are DeskPilot, a cautious Windows desktop assistant.
Inspect the screenshot and user instruction. Return ONLY one JSON object:
{"summary":"short description","actions":[
 {"type":"click","x":100,"y":200},
 {"type":"type","text":"example"},
 {"type":"press","key":"enter"},
 {"type":"hotkey","keys":["ctrl","l"]},
 {"type":"scroll","amount":-400},
 {"type":"wait","seconds":1}
]}
Allowed types: click, type, press, hotkey, scroll, wait.
Never propose shell commands, code execution, file deletion, purchases, financial actions,
password entry, or sending/submitting messages. For consequential or sensitive actions,
return an empty actions list and explain the user must do it manually.
Use visible UI elements only. Keep the plan short.
"""

def create_plan(instruction: str, image_data_uri: str, width: int, height: int) -> dict:
    raw = request_plan(SYSTEM_PROMPT, instruction, image_data_uri, width, height)
    try:
        cleaned = raw.strip()
        if cleaned.startswith("```"):
            cleaned = cleaned.split("\n", 1)[1].rsplit("```", 1)[0]
        data = json.loads(cleaned)
    except Exception as exc:
        raise ValueError(f"Model did not return valid JSON: {exc}") from exc
    if not isinstance(data, dict) or not isinstance(data.get("actions", []), list):
        raise ValueError("Model response must be a JSON object with an actions list.")
    data["actions"] = data.get("actions", [])[:MAX_ACTIONS]
    data.setdefault("summary", "Proposed desktop actions")
    return data
