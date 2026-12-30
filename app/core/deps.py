from typing import Annotated
from fastapi import Depends, Header, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jwt import InvalidTokenError   # The base exception PyJWT raises for any decode failure
                                    # (bad signature, expired, malformed, wrong algorithm)
from app.services.security import decode_access_token


# OAuth2PasswordBearer reads the Authorization header, verifies it starts with Bearer, 
# strips the prefix, returns the token string. If the header is missing or malformed, 
# it raises 401 with WWW-Authenticate: Bearer
oauth2_scheme = OAuth2PasswordBearer(tokenUrl='/auth/login')

async def get_current_user(token: Annotated[str, Depends(oauth2_scheme)]) -> dict:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail='Could not validate credentials',
        headers={'WWW-Authenticate': 'Bearer'}  # HTTP spec requires it on a 401 so the client knows which auth scheme to retry with
    )
    try:
        payload = decode_access_token(token)
    except InvalidTokenError:
        raise credentials_exception
    # decode_access_token verifies the signature (HMAC-SHA256 using settings.secret_key) and 
    # validates exp. If either fails or the token is malformed, or the algorithm doesn't match
    # it raises jwt.InvalidTokenError
    
    # payload is the dict you signed: {"sub": "7", "iat": ..., "exp": ...}. .get("sub") returns None if the claim is missing
    user_id = payload.get('sub')
    if user_id is None:
        raise credentials_exception
    
    return {
        'id': int(user_id),
        'email': 'ss@fake.com'
    }