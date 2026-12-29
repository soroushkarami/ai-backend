from fastapi import FastAPI

app = FastAPI(title="AI Backend Engine")


@app.get("/health") # decorator: register the next function as the handler for GET /health
def health() -> dict[str, str]:
    return {"status": "ok"} # FastAPI serializes this dict to JSON automatically