from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from .db import get_db
from . import crud
from .schemas import Token
from .security import create_access_token

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/refresh", response_model=Token)
async def refresh(refresh_token: str, db: AsyncSession = Depends(get_db)):
    rt = await crud.revoke_refresh_token(db, refresh_token)
    if not rt:
        raise HTTPException(status_code=400, detail="Invalid refresh token")
    # Issue new tokens
    access = create_access_token({"sub": str(rt.user_id)})
    new_rt = await crud.create_refresh_token(db, rt.user_id)
    return {"access_token": access, "refresh_token": new_rt.token}


@router.post("/logout")
async def logout(refresh_token: str, db: AsyncSession = Depends(get_db)):
    rt = await crud.revoke_refresh_token(db, refresh_token)
    if not rt:
        raise HTTPException(status_code=400, detail="Invalid refresh token")
    return {"ok": True}


