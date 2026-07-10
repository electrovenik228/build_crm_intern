from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, EmailStr, Field, field_validator
from typing import Optional

app = FastAPI(title="User Profile API")


class ProfileUpdate(BaseModel):
    username: Optional[str] = Field(None, min_length=3, max_length=30)
    email: Optional[EmailStr] = None
    age: Optional[int] = Field(None, ge=14, le=120)
    bio: Optional[str] = Field(None, max_length=200)

    @field_validator("username")
    def username_alpha_numeric(cls, v: Optional[str]) -> Optional[str]:
        if v is not None and not v.isalnum():
            raise ValueError("Username must be alphanumeric (only letters and numbers)")
        return v


class ProfileResponse(BaseModel):
    id: int
    username: str
    email: EmailStr
    age: Optional[int] = None
    bio: Optional[str] = None


# Имитация БД
user_profiles_db = {
    1: {
        "id": 1,
        "username": "baktybek",
        "email": "baktybek@example.com",
        "age": 25,
        "bio": "Developer"
    }
}


@app.get("/api/v1/profile/{user_id}", response_model=ProfileResponse, status_code=status.HTTP_200_OK)
def get_profile(user_id: int):
    profile = user_profiles_db.get(user_id)
    if not profile:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User profile with ID {user_id} not found"
        )
    return profile


@app.put("/api/v1/profile/{user_id}", response_model=ProfileResponse, status_code=status.HTTP_200_OK)
def update_profile(user_id: int, profile_data: ProfileUpdate):
    profile = user_profiles_db.get(user_id)
    if not profile:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User profile with ID {user_id} not found"
        )

    update_fields = profile_data.model_dump(exclude_unset=True)
    profile.update(update_fields)  # Обновляем объект напрямую через ссылку
    return profile