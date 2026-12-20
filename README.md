# DeskPilot

A small, open-source Windows desktop-agent MVP. DeskPilot captures a screen image, asks a configurable vision-capable model for a short structured action plan, validates that plan, and only executes it after the user confirms.

> DeskPilot is an independent project inspired by publicly described computer-use interfaces. It is not an OpenAI product and does not reproduce Skydive's private implementation.

## What this MVP does
- Captures a screenshot on request.
- Sends the screenshot and instruction to an OpenAI-compatible vision API.
- Supports hosted compatible endpoints and local endpoints such as Ollama when the selected model supports image input.
- Displays a proposed action plan before execution.
- Allows only click, type, press, hotkey, scroll, and wait actions.
- Requires explicit confirmation before computer control.
- Includes a Stop button and PyAutoGUI's corner fail-safe.
- Does not save screenshots by default.

## Important limits
This is a **snapshot-based prototype**, not a continuous low-latency video/audio system. It does not implement Skydive's real-time streaming, voice-token pipeline, overlay graphics, proprietary model stack, or internal safety stack. OpenAI's public description says Skydive streams live desktop video and, for voice, audio to its model; the public description does not disclose its complete internal architecture.

## Requirements
- Windows 10/11
- Python 3.10+
- Internet connection for hosted inference, or a running local model server
- A vision-capable model exposed through an OpenAI-compatible `/chat/completions` endpoint

This project's initial target is your laptop with roughly 6 GB usable RAM. Use hosted inference first; avoid loading large local models while developing.

## Setup (PowerShell)
```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```
Edit `.env` and set `MODEL_BASE_URL`, `MODEL_NAME`, and `MODEL_API_KEY`. Do not commit `.env` or API keys.

Run:
```powershell
uvicorn app.main:app --host 127.0.0.1 --port 8765
```
Open http://127.0.0.1:8765

If venv activation is blocked:
```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8765
```

## Model configuration examples
Hosted provider:
```env
MODEL_BASE_URL=https://your-provider.example/v1
MODEL_NAME=your-vision-model
MODEL_API_KEY=your-api-key
```
Local Ollama OpenAI-compatible endpoint (model must support images):
```env
MODEL_BASE_URL=http://127.0.0.1:11434/v1
MODEL_NAME=your-installed-vision-model
MODEL_API_KEY=
```
These are configuration patterns, not a guarantee that every provider/model supports the same multimodal request format. Check your provider's documentation.

## Safety
- The model cannot run Python, PowerShell, shell commands, or arbitrary code.
- Only documented action types are accepted.
- Coordinates are checked against screen dimensions.
- Plans are capped at 8 actions.
- Execution requires a separate confirmation.
- Review every action. Keep sensitive/high-impact actions manual.
- Press Stop or move the mouse to a screen corner to trigger PyAutoGUI's fail-safe.
- Do not use this prototype for financial transactions, password entry, account recovery, deleting files, or sending messages without personally reviewing the target and content.

## Layout
```text
deskpilot/
├── app/ (FastAPI backend, model adapter, perception, safety, actions)
├── static/ (lightweight browser UI)
├── tests/
├── .env.example
├── .gitignore
├── requirements.txt
├── LICENSE
└── README.md
```

## Roadmap
1. Snapshot-based vision and approved actions (current MVP).
2. Windows UI Automation/accessibility-tree perception.
3. Streaming capture and interruptible action scheduling.
4. Opt-in voice input and speech output.
5. Desktop overlay for status and annotations.
6. More provider adapters and hardware-aware local model recommendations.

## License
MIT. See `LICENSE`.
