from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from . import crud, schemas
from .db import get_db
from .security import create_access_token, verify_password

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", response_model=schemas.Token)
async def register(
    user_in: schemas.UserCreate, db: AsyncSession = Depends(get_db)
):
    existing = await crud.get_user_by_email(db, user_in.email)
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
    user = await crud.create_user(db, user_in.email, user_in.password)
    access = create_access_token({"sub": str(user.id)})
    refresh = await crud.create_refresh_token(db, user.id)
    return {"access_token": access, "refresh_token": refresh.token}


@router.post("/login", response_model=schemas.Token)
async def login(
    user_in: schemas.UserCreate, db: AsyncSession = Depends(get_db)
):
    user = await crud.get_user_by_email(db, user_in.email)
    if not user or not verify_password(user_in.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials"
        )
    access = create_access_token({"sub": str(user.id)})
    refresh = await crud.create_refresh_token(db, user.id)
    return {"access_token": access, "refresh_token": refresh.token}


