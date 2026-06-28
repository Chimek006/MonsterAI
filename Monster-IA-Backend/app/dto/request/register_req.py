import re
from pydantic import AliasChoices, BaseModel, EmailStr, Field, field_validator, model_validator

class RegisterRequest(BaseModel):
    email: EmailStr
    username: str
    password: str
    confirm_password: str = Field(validation_alias=AliasChoices("confirm_password", "confirmPassword"))
    is_prefers_sugar_free: bool | None = Field(
        default=None,
        validation_alias=AliasChoices("is_prefers_sugar_free", "isPrefersSugarFree"),
    )
    is_prefers_sweet: bool = Field(
        default=False,
        validation_alias=AliasChoices("is_prefers_sweet", "isPrefersSweet"),
    )
    is_prefers_sour: bool = Field(
        default=False,
        validation_alias=AliasChoices("is_prefers_sour", "isPrefersSour"),
    )
    is_prefers_moderate: bool = Field(
        default=False,
        validation_alias=AliasChoices("is_prefers_moderate", "isPrefersModerate"),
    )
    
    @field_validator('password')
    @classmethod
    def validate_password(cls, v: str) -> str:
        if len(v) < 8:
            raise ValueError('Password must be at least 8 characters long')
        if not any(char.isupper() for char in v):
            raise ValueError('Password must contain at least one uppercase letter')
        if not any(char.isdigit() for char in v):
            raise ValueError('Password must contain at least one digit')
        if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", v):
            raise ValueError('Password must contain at least one special character')
        return v
    
    @model_validator(mode='after')
    def check_passwords_match(self) -> 'RegisterRequest':
        if self.password != self.confirm_password:
            raise ValueError('Passwords do not match')
        return self
