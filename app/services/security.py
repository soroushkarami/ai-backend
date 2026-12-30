import bcrypt
import jwt  # the package is PyJWT, the module is jwt
from datetime import datetime, timedelta, timezone
from app.core.config import settings

# === bcrypt ===
def hash_password(password: str) -> str:
    """
    Hash a plaintext password for storage. Returns the $2b$... string.
    """
    salt = bcrypt.gensalt(rounds=12)    # generates a fresh random salt at cost factor 12
                                        # 12 is the standard production cost. Don't drop
                                        # it to 4 "to make it fast"
    hashed = bcrypt.hashpw(password.encode('utf-8'), salt)  
    # converting str → bytes
    # hashpw(bytes, bytes) returns bytes (the $2b$12$<salt><digest> string)
    
    return hashed.decode('utf-8')   # converting bytes → str so we 
                                    # can store it in Postgres as TEXT 
       

def verify_password(password: str, hashed: str) -> bool:
    """
    Compare a plaintext attempt against a stored bcrypt hash.
    """
    return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))


# === JWT ===
ALGORITHM = 'HS256'
ACCESS_TOKEN_EXPIRE_MINUTES = 30

def create_access_token(subject: ste | int) -> str:
    """
    Sign a JWT for the given user id. Returns the token string.
    """
    now = datetime.now(timezone.utc)    # always UTC for tokens
    payload = {  # a dict of claims
        'sub': str(subject),
        'iat': now,
        'exp': now + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    }
    return jwt.encode(  # Returning the token string
        payload,
        settings.secret_key,
        algorithm=ALGORITHM
    )   
    
    
def decode_access_token(token: str) -> dict:
    """
    Verify signature + expiry and return the payload. Raises jwt.InvalidTokenError.
    """
    return jwt.decode(
        token,
        settings.secret_key,
        algorithms=[ALGORITHM]  # Note algorithms (plural, list) on decode vs 
                                # algorithm (singular, string) on encode that's 
                                # an actual API quirk
    )