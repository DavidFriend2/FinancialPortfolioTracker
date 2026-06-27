""" Endpoints for User management (admin use cases) """

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.schemas import UserCreate, UserUpdate, UserOut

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
    result = await db.execute(text(_USER_SELECT))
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


@router.post("", response_model=UserOut, status_code=status.HTTP_201_CREATED)
async def create_user(payload: UserCreate, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        text("""
            INSERT INTO portfolio_tracker_schema."user" (username, email, password_hash)
            VALUES (:username, :email, :password_hash)
            RETURNING user_id
        """),
        {"username": payload.username, "email": payload.email, "password_hash": payload.password_hash},
    )
    new_id = result.scalar_one()
    await db.commit()
    result = await db.execute(text(_USER_SELECT + " WHERE u.user_id = :id"), {"id": new_id})
    return result.mappings().one()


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
async def delete_user(user_id: int, db: AsyncSession = Depends(get_db)):
    check = await db.execute(
        text('SELECT 1 FROM portfolio_tracker_schema."user" WHERE user_id = :id'),
        {"id": user_id},
    )
    if not check.one_or_none():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    # Null out advisor references before deleting the advisor record
    await db.execute(
        text("UPDATE portfolio_tracker_schema.investor SET advisor_id = NULL WHERE advisor_id = :id"),
        {"id": user_id},
    )
    # Delete transactions belonging to this user's portfolios
    await db.execute(
        text("""
            DELETE FROM portfolio_tracker_schema.transaction
            WHERE portfolio_id IN (
                SELECT portfolio_id FROM portfolio_tracker_schema.portfolio WHERE owner_id = :id
            )
        """),
        {"id": user_id},
    )
    await db.execute(
        text("DELETE FROM portfolio_tracker_schema.portfolio WHERE owner_id = :id"),
        {"id": user_id},
    )
    await db.execute(
        text("DELETE FROM portfolio_tracker_schema.investor WHERE user_id = :id"),
        {"id": user_id},
    )
    await db.execute(
        text("DELETE FROM portfolio_tracker_schema.financial_advisor WHERE user_id = :id"),
        {"id": user_id},
    )
    # Delete watch entries then the lists themselves
    await db.execute(
        text("""
            DELETE FROM portfolio_tracker_schema.watches
            WHERE watch_list_id IN (
                SELECT list_id FROM portfolio_tracker_schema.watch_list WHERE owner_id = :id
            )
        """),
        {"id": user_id},
    )
    await db.execute(
        text("DELETE FROM portfolio_tracker_schema.watch_list WHERE owner_id = :id"),
        {"id": user_id},
    )
    await db.execute(
        text("DELETE FROM portfolio_tracker_schema.site_usage_log WHERE user_id = :id"),
        {"id": user_id},
    )
    await db.execute(
        text('DELETE FROM portfolio_tracker_schema."user" WHERE user_id = :id'),
        {"id": user_id},
    )
    await db.commit()
