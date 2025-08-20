from sqlalchemy.future import select
from .models import User, RefreshToken
from .security import hash_password
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import datetime, timedelta
from .config import settings
import secrets


async def get_user_by_email(db: AsyncSession, email: str):
    q = await db.execute(select(User).where(User.email == email))
    return q.scalars().first()


async def get_user_by_id(db: AsyncSession, user_id: int):
    q = await db.execute(select(User).where(User.id == int(user_id)))
    return q.scalars().first()


async def create_user(db: AsyncSession, email: str, password: str):
    user = User(email=email, hashed_password=hash_password(password))
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return user


async def create_refresh_token(db: AsyncSession, user_id: int):
    token = secrets.token_urlsafe(64)
    expires = datetime.utcnow() + timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS)
    rt = RefreshToken(user_id=user_id, token=token, expires_at=expires)
    db.add(rt)
    await db.commit()
    await db.refresh(rt)
    return rt


async def revoke_refresh_token(db: AsyncSession, token_str: str):
    q = await db.execute(select(RefreshToken).where(RefreshToken.token == token_str))
    rt = q.scalars().first()
    if not rt:
        return None
    rt.revoked = True
    db.add(rt)
    await db.commit()
    return rt


