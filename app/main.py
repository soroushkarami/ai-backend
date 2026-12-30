from fastapi import FastAPI, Depends
from typing import Annotated
from app.core.deps import get_current_user


the_app = FastAPI(title="AI Backend Engine")

@the_app.get("/health") # decorator: register the next function as the handler for GET /health
def health() -> dict[str, str]:
    return {"status": "ok"} # FastAPI serializes this dict to JSON automatically


@the_app.get("/me")
async def me(user: Annotated[dict, Depends(get_current_user)]):
    return user