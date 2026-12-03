

from fastapi import FastAPI, UploadFile, File, HTTPException
from app.services.image_analysis import analyze_image

app = FastAPI(title="TruthScan AI")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/v1/analyze/image")
async def analyze(file: UploadFile = File(...)):
    if file.content_type not in [
        "image/jpeg",
        "image/png",
        "image/webp"
    ]:
        raise HTTPException(
            status_code=400,
            detail="Unsupported image format"
        )

    data = await file.read()

    if len(data) > 12 * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail="Image too large"
        )

    try:
        result = analyze_image(data)
        return result
    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Invalid image file"
        )
