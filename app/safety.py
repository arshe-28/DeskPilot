from .config import MAX_ACTIONS

ALLOWED_TYPES = {"click", "type", "press", "hotkey", "scroll", "wait"}
ALLOWED_KEYS = {"enter","tab","esc","escape","space","backspace","delete","up","down","left","right","home","end","pageup","pagedown","ctrl","alt","shift","win","a","c","v","x","z","y","l","f5"}

def validate_plan(plan: dict, width: int, height: int) -> list[dict]:
    if not isinstance(plan, dict) or not isinstance(plan.get("actions"), list):
        raise ValueError("Invalid plan structure.")
    actions = plan["actions"]
    if len(actions) > MAX_ACTIONS:
        raise ValueError("Plan contains too many actions.")
    clean = []
    for action in actions:
        if not isinstance(action, dict) or action.get("type") not in ALLOWED_TYPES:
            raise ValueError("Plan contains an unsupported action.")
        kind = action["type"]
        if kind == "click":
            x, y = action.get("x"), action.get("y")
            if not isinstance(x, int) or not isinstance(y, int) or not (0 <= x < width and 0 <= y < height):
                raise ValueError("Click coordinates are outside the captured screen.")
            clean.append({"type":kind,"x":x,"y":y})
        elif kind == "type":
            value = action.get("text")
            if not isinstance(value, str) or len(value) > 500:
                raise ValueError("Typed text must be a string of at most 500 characters.")
            clean.append({"type":kind,"text":value})
        elif kind == "press":
            key = str(action.get("key","")).lower()
            if key not in ALLOWED_KEYS: raise ValueError(f"Key is not allowlisted: {key}")
            clean.append({"type":kind,"key":key})
        elif kind == "hotkey":
            keys = action.get("keys")
            if not isinstance(keys,list) or not 1 <= len(keys) <= 3: raise ValueError("Hotkey must contain 1 to 3 keys.")
            keys = [str(k).lower() for k in keys]
            if any(k not in ALLOWED_KEYS for k in keys): raise ValueError("Hotkey contains a key that is not allowlisted.")
            clean.append({"type":kind,"keys":keys})
        elif kind == "scroll":
            amount = action.get("amount")
            if not isinstance(amount,int) or not -800 <= amount <= 800: raise ValueError("Scroll amount must be between -800 and 800.")
            clean.append({"type":kind,"amount":amount})
        elif kind == "wait":
            seconds = action.get("seconds",1)
            if not isinstance(seconds,(int,float)) or not 0 <= seconds <= 3: raise ValueError("Wait must be between 0 and 3 seconds.")
            clean.append({"type":kind,"seconds":float(seconds)})
    return clean
