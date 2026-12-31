from fastapi import FastAPI

from app.advertisers.router import router as advertisers_router

app = FastAPI(title="Campaign Metrics API")

app.include_router(advertisers_router)


@app.get("/health")
def health_status() -> dict[str, str]:
    return {"status": "ok"}
