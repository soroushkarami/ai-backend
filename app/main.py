from fastapi import FastAPI, Depends
from typing import Annotated
from app.core.deps import get_current_user


app = FastAPI(title="AI Backend Engine")

@app.get("/health") # decorator: register the next function as the handler for GET /health
def health() -> dict[str, str]:
    return {"status": "ok"} # FastAPI serializes this dict to JSON automatically


@app.get("/me")
async def me(user: Annotated[dict, Depends(get_current_user)]):
    return user