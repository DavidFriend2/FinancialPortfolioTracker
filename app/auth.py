""" Authentication service """

from datetime import datetime, timedelta, UTC
from jose import JWTError, jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from pwdlib import PasswordHash
from sqlalchemy import text, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models import User, UserType, Investor

SECRET_KEY = 'cs4604'
ALGORITHM = 'HS256'
TOKEN_EXPIRATION_MINUTES = 30

password_hasher = PasswordHash.recommended()
oauth2 = OAuth2PasswordBearer(tokenUrl='login')


# Verifies the provided plaintext password against the provided password hash value
def verify_password(password_plain: str, password_hash: str):
    return password_hasher.verify(password_plain, password_hash)


# Authenticates the provided login credentials
async def authenticate(username: str, password: str, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(User).from_statement(text('SELECT * FROM portfolio_tracker_schema."user" WHERE username = :username')),
        {'username': username}
    )
    user: User | None = result.scalar_one_or_none()

    if user is None or not verify_password(password, user.password_hash):
        return None

    return user

# Finds the user type for the provided generic user entity
async def get_user_type(user: User, db: AsyncSession = Depends(get_db)):
    # User is an administrator
    if user.is_admin:
        return UserType.ADMIN

    # Determine whether the user is an investor
    result = await db.execute(
        select(Investor).from_statement(text(
            'SELECT * FROM portfolio_tracker_schema.investor WHERE user_id = :user_id'
        )),
        {'user_id': user.user_id}
    )
    if result.scalar_one_or_none() is not None:
        return UserType.INVESTOR

    # User is an advisor if it is not an admin or investor
    return UserType.ADVISOR


# Gets the authenticated user from the bearer token
async def get_current_user(token: str = Depends(oauth2), db: AsyncSession = Depends(get_db)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str | None = payload.get("sub")
    except JWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")

    if username is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")

    result = await db.execute(
        select(User).from_statement(text('SELECT * FROM portfolio_tracker_schema."user" WHERE username = :username')),
        {"username": username},
    )
    user: User | None = result.scalar_one_or_none()
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
    return user


# Requires the authenticated user to be an administrator
async def require_admin_user(current_user: User = Depends(get_current_user)):
    if not current_user.is_admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Administrator privileges required",
        )
    return current_user


# Generates a JWT encoded with the provided data
def generate_token(data: dict):
    expiration = datetime.now(UTC) + timedelta(minutes=TOKEN_EXPIRATION_MINUTES)
    token_data = data.copy() | {'exp': expiration}
    return jwt.encode(token_data, SECRET_KEY, algorithm=ALGORITHM)
