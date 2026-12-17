# PCB Intelligence

A demo-capable PCB quality inspection application with an upload workspace, defect visualization, report generation, and integration points for YOLO, RAG, and Ollama.

## Run with FastAPI

```powershell
& .\backend\.venv\Scripts\python.exe -m pip install -r .\backend\requirements.txt
& .\backend\.venv\Scripts\python.exe -m uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000
```

Open http://127.0.0.1:8000.

## Run with Streamlit

```powershell
& .\backend\.venv\Scripts\python.exe -m pip install -r .\requirements.txt
& .\backend\.venv\Scripts\python.exe -m streamlit run app.py
```

Open http://127.0.0.1:8501.

## Deploy to Streamlit Community Cloud

1. Create a public or authorized GitHub repository for this workspace.
2. Commit `app.py`, `requirements.txt`, `README.md`, and `.streamlit/config.toml`.
3. Open https://share.streamlit.io and select **Create app**.
4. Choose the GitHub repository and branch.
5. Set **Main file path** to `app.py`.
6. Set **Python version** to a supported release if the platform requests it.
7. Select **Deploy**.

The Streamlit Cloud version uses deterministic demo inspection results. Add a hosted YOLO API or replace the demo detector in `app.py` before real production use. Ollama is not available directly on Streamlit Community Cloud and should be hosted separately as a REST service.

## API

- `GET /api/health` reports service status.
- `POST /api/inspect` accepts a multipart image upload and returns defect boxes, confidence scores, sources, and recommendations.

## Integration notes

The current detector uses deterministic demo defects for UI development. Replace `inspect()` in `backend/main.py` with YOLO/OpenCV/PyTorch inference and replace the static recommendation/sources with a local vector search and Ollama generation pipeline.
