""" Endpoints for User management (admin use cases) """

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth import require_user_type, get_password_hash
from app.database import get_db
from app.models import UserType
from app.routers.reports import site_usage_summary
from app.schemas import UserCreate, UserUpdate, UserOut, UserPasswordResetIn

router = APIRouter(prefix="/users", tags=["Users"])

_USER_SELECT = """
               SELECT u.user_id,
                      u.username,
                      u.email,
                      u.is_admin,
                      CASE
                          WHEN u.is_admin THEN 'ADMIN'
                          WHEN i.user_id IS NOT NULL THEN 'INVESTOR'
                          WHEN fa.user_id IS NOT NULL THEN 'ADVISOR'
                          ELSE 'UNKNOWN'
                          END AS user_type
               FROM portfolio_tracker_schema."user" u
                        LEFT JOIN portfolio_tracker_schema.investor i ON u.user_id = i.user_id
                        LEFT JOIN portfolio_tracker_schema.financial_advisor fa ON u.user_id = fa.user_id
               """


@router.get("", response_model=list[UserOut])
async def list_users(db: AsyncSession = Depends(get_db)):
    result = await db.execute(text(_USER_SELECT + "ORDER BY u.username"))
    return result.mappings().all()


@router.get("/{user_id}", response_model=UserOut)
async def get_user(user_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        text(_USER_SELECT + " WHERE u.user_id = :id"),
        {"id": user_id},
    )
    user = result.mappings().one_or_none()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return user


@router.patch("/{user_id}", response_model=UserOut)
async def update_user(user_id: int, payload: UserUpdate, db: AsyncSession = Depends(get_db)):
    check = await db.execute(
        text('SELECT 1 FROM portfolio_tracker_schema."user" WHERE user_id = :id'),
        {"id": user_id},
    )
    if not check.one_or_none():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    await db.execute(
        text("""
             UPDATE portfolio_tracker_schema."user"
             SET username      = COALESCE(:username, username),
                 email         = COALESCE(:email, email),
                 password_hash = COALESCE(:password_hash, password_hash)
             WHERE user_id = :id
             """),
        {
            "id": user_id,
            "username": payload.username,
            "email": payload.email,
            "password_hash": payload.password_hash,
        },
    )
    await db.commit()
    result = await db.execute(text(_USER_SELECT + " WHERE u.user_id = :id"), {"id": user_id})
    return result.mappings().one()


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(
        user_id: int,
        db: AsyncSession = Depends(get_db),
        _admin=Depends(require_user_type(UserType.ADMIN))
):
    check = await db.execute(
        text('SELECT 1 FROM portfolio_tracker_schema."user" WHERE user_id = :id'),
        {"id": user_id},
    )
    if not check.one_or_none():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    # Update any stocks with the deleted user's ID to have the caller's user ID
    await db.execute(
        text("""
             UPDATE portfolio_tracker_schema.stock
             SET updated_by_id = :caller_user_id
             WHERE updated_by_id = :delete_user_id
             """),
        {"caller_user_id": _admin.user_id, "delete_user_id": user_id}
    )

    # Delete the target user (other references are cascaded)
    await db.execute(
        text('DELETE FROM portfolio_tracker_schema."user" WHERE user_id = :id'),
        {"id": user_id},
    )
    await db.commit()


@router.post("/{user_id}/reset-password", status_code=status.HTTP_204_NO_CONTENT)
async def reset_password(
        user_id: int,
        payload: UserPasswordResetIn,
        db: AsyncSession = Depends(get_db),
        _admin=Depends(require_user_type(UserType.ADMIN))
):
    check = await db.execute(
        text('SELECT 1 FROM portfolio_tracker_schema."user" WHERE user_id = :id'),
        {"id": user_id},
    )
    if not check.one_or_none():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    await db.execute(
        text("""
             UPDATE portfolio_tracker_schema."user"
             SET password_hash = :password_hash
             WHERE user_id = :id
             """),
        {"password_hash": get_password_hash(payload.new_password), "id": user_id}
    )
    await db.commit()


@router.post("/admins", status_code=status.HTTP_201_CREATED)
async def create_admin(
        payload: UserCreate,
        db: AsyncSession = Depends(get_db),
        _admin=Depends(require_user_type(UserType.ADMIN))
):
    try:
        await create_user(payload, db, is_admin=True)
        await db.commit()
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


async def create_user(payload: UserCreate, db: AsyncSession, is_admin: bool = False):
    username_check = await db.execute(
        text('SELECT * FROM portfolio_tracker_schema."user" WHERE username = :username'),
        {"username": payload.username}
    )
    if username_check.one_or_none():
        raise Exception("Username already in use")

    email_check = await db.execute(
        text('SELECT * FROM portfolio_tracker_schema."user" WHERE email = :email'),
        {"email": payload.email}
    )
    if email_check.one_or_none():
        raise Exception("Email already in use")

    result = await db.execute(
        text("""
             INSERT INTO portfolio_tracker_schema."user" (username, email, password_hash, is_admin)
             VALUES (:username, :email, :password_hash, :is_admin)
             RETURNING user_id
             """),
        {
            "username": payload.username,
            "email": payload.email,
            "password_hash": get_password_hash(payload.password),
            "is_admin": is_admin
        }
    )
    return result.scalar_one()
