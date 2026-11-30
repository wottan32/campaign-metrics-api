from fastapi import FastAPI

app = FastAPI(title="Campaign Metrics API")

@app.get("/health")
def health_status() -> dict[str, str]:
    return {"status": "ok"}

