""" Login endpoint """

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth import authenticate, generate_token, get_user_type
from app.database import get_db
from app.models import User
from app.schemas import LoginIn, LoginOut

router = APIRouter(prefix='/login', tags=['Login/Logout'])


@router.post('', response_model=LoginOut)
async def login(payload: LoginIn, db: AsyncSession = Depends(get_db)):
    user: User | None = await authenticate(payload.username, payload.password, db)

    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Incorrect username or password')

    role = await get_user_type(user, db)
    token = generate_token({'sub': user.username})
    return LoginOut(user_id=user.user_id, username=user.username, role=role, token=token)
