# Ollama + FastAPI (Gemma:2b)

This repository contains a FastAPI app that connects to an Ollama Gemma:2b model running in Docker. This README explains how to set up a local development environment, run the model container, and start the FastAPI app.

## Prerequisites
- Docker installed and running
- Python 3.8+ and `venv`
- `pip` (comes with Python)

## Clone

```bash
git clone <your-repo-url>
cd fastapi_docker/
```

## Virtual environment (macOS / zsh)

Create and activate a virtual environment (recommended path: `.venv`):

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install Python dependencies (if `requirements.txt` exists):

```bash
pip install -r requirements.txt
# If no requirements file, at minimum install:
pip install fastapi uvicorn requests
```

Note: Do NOT run the `activate` script with `python3` — use `source` (or `.`) to activate the shell environment.

## Run Ollama (Docker) with Gemma:2b

This project expects an Ollama-compatible model endpoint to be available. If you run Ollama/Gemma in Docker, make sure the model service is listening on a port the FastAPI app can reach (commonly `11434`).

Example (adapt to your image or deployment):

```bash
# Example: run your Ollama image and expose the model API port
docker run --rm -p 11434:11434 <your-ollama-image-or-service>

# Or use your existing Ollama setup; ensure the model Gemma:2b is loaded and reachable.
```

If you use the Ollama CLI locally instead of Docker, ensure the service is up and the model `gemma:2b` is available.

## Start the FastAPI app

Run the FastAPI app with `uvicorn`. Replace `module:app` with your app module if different. If your main file is `fastapi-connecion.py` and it exposes an `app` object, run:

```bash
uvicorn fastapi-connecion:app --reload --host 0.0.0.0 --port 8000
```

After the server starts, open the interactive API docs at:

http://127.0.0.1:8000/docs

## Troubleshooting
- If you see a `SyntaxError` when trying to activate the venv, you probably executed the `activate` script with `python3`. Activate using `source .venv/bin/activate` instead.
- Confirm Docker container exposes the model port (e.g., `11434`) and that the FastAPI app points to the correct host/port.

## Notes
- Adjust Docker commands to your specific Ollama image or service.
- If your app module name differs, update the `uvicorn` command accordingly.

If you'd like, I can add a `requirements.txt`, a small run script, or an example `docker-compose.yml` to simplify startup — tell me which you prefer.
