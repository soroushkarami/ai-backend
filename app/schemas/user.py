from datetime import datetime
from pydantic import (
    BaseModel,  # makes the class validate data when instantiated.
    ConfigDict,
    EmailStr,   # a special string type that validates email format
    Field   # lets you attach constraints to a single field (min_length, max_length, etc.)
    )

# The class is the schema (the shape/rule); an instance is data
class UserCreate(BaseModel):
    model_config = ConfigDict(extra='forbid')
    # model_config is a special attribute name Pydantic recognizes  
    # ConfigDict is just a typed dict which does autocompletion and typo checking. 
    # we reject extra fields in the JSON body while creating a user
    
    email: EmailStr
    password: str = Field(min_length=8, max_length=72)
    full_name: str | None = None    # str | None mean accept either str or None 
    # = None means the field is optional and defaults to None
    # Without = None, full_name: str | None would still be required
    
    
class UserLogin(BaseModel):
    model_config = ConfigDict(extra='forbid')
    
    email: EmailStr
    password: str
    
    
class UserRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    # from_attributes=True lets Pydantic build the model by reading attributes
    # off an object (obj.id, obj.email) instead of only dict keys
    
    id: int
    email: EmailStr
    full_name: str | None = None
    created_at: datetime
    
    
class Token(BaseModel):
    access_token: str   # The client stores it and sends it back on every 
                        # protected request as Authorization: Bearer <access_token>. 
                        # It's the "proof of login" that get_token in deps.py will read
    
    token_type: str = "bearer"  # tells the client how to use the token: put it in 
                                # the Authorization header prefixed with Bearer