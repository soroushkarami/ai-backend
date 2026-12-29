from datetime import datetime
from pydantic import (
    BaseModel,
    ConfigDict,
    EmailStr,
    Field
    )

class UserCreate(BaseModel):
    model_config = ConfigDict(extra='forbid')   # forbidding adding extra keys while creating a user
    
    email: EmailStr
    password: str = Field(min_length=8, max_length=72)
    full_name: str | None = None
    # str | None = None means the field is optional and defaults to None
    
    
class UserLogin(BaseModel):
    model_config = ConfigDict(extra='forbid')
    
    email: EmailStr
    password: str
    
    
class UserRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    email: EmailStr
    full_name: str | None = None
    created_at: datetime
    
    
class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"