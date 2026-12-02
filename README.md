# Beau Movement Monitor

ECE 5540 — Project Assignment 3 · Charlie Brunson

This prototype reviews a video for dog movement. YOLO detects the dog, and the program estimates movement from changes in the center of its bounding box. The activity agent chooses a report focus, and the guidance agent can retrieve an ASPCA passage and use Gemma to draft a short owner note. If average movement exceeds the demo threshold, the runner opens one of three prerecorded calming messages. The movement score is a prototype playback trigger, not a measure of anxiety.

## Setup

Use Windows PowerShell and Python 3.11. Open PowerShell in the project folder, where `run_agentic_monitor.py` is located. Make sure `yolo11n.pt` is in that folder. To test playback, keep `voice_1.m4a`, `voice_2.m4a`, and `voice_3.m4a` next to the runner and use a Windows media player that can open M4A files.

1. Create a virtual environment and install the Python dependencies.

   ```powershell
   py -3.11 -m venv .venv
   .\.venv\Scripts\python.exe -m pip install ultralytics opencv-python requests beautifulsoup4
   ```

2. Install and open [Ollama for Windows](https://ollama.com/download/windows). In a new PowerShell window, download the model.

   ```powershell
   ollama pull gemma3:1b
   ```

   Keep Ollama running so Python can reach it at `http://127.0.0.1:11434`. The model runs locally and needs no API key. Internet access is needed for setup and the live ASPCA lookup.

## Run the project

From the project folder, run the monitor on the sample clip if available, or substitute a path to another video containing one dog.

```powershell
.\.venv\Scripts\python.exe .\run_agentic_monitor.py .\Beau_video.mov
```

Supported extensions are `.mp4`, `.avi`, `.mov`, and `.mkv`. Put paths with spaces in quotes.

The terminal prints the detector results, activity handoff, playback decision, report focus, and owner note. The detector writes run details to `dog_monitor.log`. In the demonstrated Beau clip, the detector found 74 dog detections and measured an average of 23.61 pixels. That was below the 30-pixel demo threshold, so no recording played. With fewer than two detections, the handoff reports low confidence and skips guidance retrieval. The exact wording of generated guidance can vary.

## Check individual components

Run these from the project folder. Neither test needs a video.

```powershell
.\.venv\Scripts\python.exe .\model_client.py
.\.venv\Scripts\python.exe .\guidance_tool.py
```

The first checks the Ollama connection. The second should print the ASPCA URL and a paragraph about pacing. If the runner prints `Owner note unavailable`, check that Ollama is running and the ASPCA site is reachable. If it reports a missing recording, check the filenames in the project folder.

## Project files

| File | Role |
|---|---|
| `run_agentic_monitor.py` | Runs the workflow, opens recordings, and prints the report |
| `dog_monitor.py` | Validates the video, runs YOLO, and measures movement |
| `activity_agent.py` | Builds the detector handoff and validates the report focus |
| `guidance_agent.py` | Retrieves background material when appropriate and generates the owner note |
| `guidance_tool.py` | Fetches the ASPCA page and extracts a matching paragraph |
| `model_client.py` | Sends prompts to the local Ollama API |
| `PA3_Eval_Suite.json` | Test cases and expected outcomes for the PA3 submission |
