from fastapi import FastAPI, File, Form, UploadFile, HTTPException
from app.services.nemotron import analyze_bug_screenshot

app = FastAPI(title="BugSight AI", version="0.1.0")


@app.get("/health")
def health_check():
    return {"status": "ok", "service": "BugSight AI"}


@app.post("/analyze")
async def analyze_bug(
    file: UploadFile = File(...),
    error_logs: str = Form(default=""),
):
    if not file.content_type or not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="Please upload an image file (PNG, JPG, WebP).")

    image_bytes = await file.read()
    try:
        report = analyze_bug_screenshot(
            image_bytes=image_bytes,
            mime_type=file.content_type,
            error_logs=error_logs,
        )
        return {"status": "success", "report": report}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
