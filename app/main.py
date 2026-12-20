from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from .perception import capture_screen_jpeg
from .planner import create_plan
from .safety import validate_plan
from .executor import execute_actions, request_stop

BASE_DIR = Path(__file__).resolve().parent.parent
app = FastAPI(title="DeskPilot", version="0.1.0")
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")

class PlanRequest(BaseModel):
    instruction: str = Field(min_length=3, max_length=1000)

class ExecuteRequest(BaseModel):
    actions: list[dict]
    confirm: bool = False

@app.get("/")
def home():
    return FileResponse(BASE_DIR / "static" / "index.html")

@app.get("/api/status")
def status():
    from .config import MODEL_BASE_URL, MODEL_NAME
    return {"configured": bool(MODEL_BASE_URL and MODEL_NAME), "model": MODEL_NAME or None}

@app.post("/api/plan")
def plan(request: PlanRequest):
    try:
        image_uri, width, height = capture_screen_jpeg()
        result = create_plan(request.instruction, image_uri, width, height)
        actions = validate_plan(result, width, height)
        return {"summary":str(result.get("summary",""))[:500],"actions":actions,
                "screen":{"width":width,"height":height},
                "note":"Review every action. Nothing has been executed yet."}
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc))

@app.post("/api/execute")
def execute(request: ExecuteRequest):
    if not request.confirm:
        raise HTTPException(status_code=400, detail="Explicit confirmation is required.")
    try:
        import pyautogui
        actions = validate_plan({"actions":request.actions}, pyautogui.size().width, pyautogui.size().height)
        execute_actions(actions)
        return {"ok":True,"message":"Approved actions completed."}
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc))

@app.post("/api/stop")
def stop():
    request_stop()
    return {"ok":True,"message":"Stop requested."}
