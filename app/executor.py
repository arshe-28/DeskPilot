import time
import pyautogui

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.15
_stop_requested = False

def request_stop():
    global _stop_requested
    _stop_requested = True

def execute_actions(actions: list[dict]) -> None:
    global _stop_requested
    _stop_requested = False
    for action in actions:
        if _stop_requested:
            raise RuntimeError("Execution stopped by user.")
        kind = action["type"]
        if kind == "click": pyautogui.click(action["x"], action["y"])
        elif kind == "type": pyautogui.write(action["text"], interval=0.01)
        elif kind == "press": pyautogui.press(action["key"])
        elif kind == "hotkey": pyautogui.hotkey(*action["keys"])
        elif kind == "scroll": pyautogui.scroll(action["amount"])
        elif kind == "wait": time.sleep(action["seconds"])
