from typing import Annotated
from fastapi import Depends, Header, HTTPException, status


async def get_token(authorization: Annotated[str | None, Header()] = None) -> str:
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(
            status_code = status.HTTP_401_UNAUTHORIZED,
            detail = "Not authorized"
        )
    return authorization.removeprefix("Bearer ")


async def get_current_user(token: Annotated[str, Depends(get_token)]) -> dict:
    return {
        "id":1,
        "email": "ss@fake.com"
    }