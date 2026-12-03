from fastapi import FastAPI

app = FastAPI(title="TruthScan AI")

@app.get("/health")
def health():
    return {"status": "ok"}
