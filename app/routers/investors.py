""" Endpoints for Investor management """

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.routers.users import create_user
from app.schemas import InvestorUpdate, InvestorOut, UserCreate, InvestorAssign

router = APIRouter(prefix="/investors", tags=["Investors"])

_INVESTOR_SELECT = """
                   SELECT i.user_id,
                          i.advisor_id,
                          u.username,
                          u.email
                   FROM portfolio_tracker_schema.investor i
                            JOIN portfolio_tracker_schema."user" u ON i.user_id = u.user_id \
                   """


@router.get("", response_model=list[InvestorOut])
async def list_investors(db: AsyncSession = Depends(get_db)):
    result = await db.execute(text(_INVESTOR_SELECT))
    return result.mappings().all()


@router.get("/{user_id}", response_model=InvestorOut)
async def get_investor(user_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        text(_INVESTOR_SELECT + " WHERE i.user_id = :id"),
        {"id": user_id},
    )
    investor = result.mappings().one_or_none()
    if not investor:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Investor not found")
    return investor


@router.post("", response_model=InvestorOut, status_code=status.HTTP_201_CREATED)
async def create_investor(payload: UserCreate, db: AsyncSession = Depends(get_db)):
    try:
        async with db.begin():
            user_id = await create_user(payload, db)
            await db.execute(text(
                """
                INSERT INTO portfolio_tracker_schema.investor (user_id)
                VALUES (:user_id)
                """
            ), {"user_id": user_id})
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

    result = await db.execute(
        text(_INVESTOR_SELECT + " WHERE i.user_id = :id"),
        {"id": user_id},
    )
    return result.mappings().one()


@router.patch("/{user_id}", response_model=InvestorOut)
async def update_investor(user_id: int, payload: InvestorUpdate, db: AsyncSession = Depends(get_db)):
    check = await db.execute(
        text("SELECT 1 FROM portfolio_tracker_schema.investor WHERE user_id = :id"),
        {"id": user_id},
    )
    if not check.one_or_none():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Investor not found")
    await db.execute(
        text("""
             UPDATE portfolio_tracker_schema.investor
             SET advisor_id = COALESCE(:advisor_id, advisor_id)
             WHERE user_id = :id
             """),
        {"id": user_id, "advisor_id": payload.advisor_id},
    )
    await db.commit()
    result = await db.execute(
        text(_INVESTOR_SELECT + " WHERE i.user_id = :id"),
        {"id": user_id},
    )
    return result.mappings().one()


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_investor(user_id: int, db: AsyncSession = Depends(get_db)):
    check = await db.execute(
        text("SELECT 1 FROM portfolio_tracker_schema.investor WHERE user_id = :id"),
        {"id": user_id},
    )
    if not check.one_or_none():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Investor not found")

    await db.execute(
        text("""
             DELETE
             FROM portfolio_tracker_schema.transaction
             WHERE portfolio_id IN (SELECT portfolio_id FROM portfolio_tracker_schema.portfolio WHERE owner_id = :id)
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
    await db.commit()


@router.get("/username/{username}", response_model=InvestorOut)
async def get_investor_by_username(username: str, db: AsyncSession = Depends(get_db)):
    result = await db.execute(text(
        """
        SELECT i.user_id, i.advisor_id, u.username, u.email
        FROM portfolio_tracker_schema.investor i
        JOIN portfolio_tracker_schema."user" u ON i.user_id = u.user_id
        WHERE u.username = :username
        """
    ), {"username": username})
    row = result.mappings().one_or_none()
    if row is None:
        raise HTTPException(status_code=404, detail="Investor not found")
    return InvestorOut(**row)


@router.patch("/{user_id}/advisor")
async def investor_assign(user_id: int, payload: InvestorAssign, db: AsyncSession = Depends(get_db)):
    await db.execute(text(
        """
        UPDATE portfolio_tracker_schema.investor
        SET advisor_id = :advisor_id
        WHERE user_id = :user_id
        """
    ), {"user_id": user_id, "advisor_id": payload.advisor_id})
    await db.commit()
    return {"message": "Advisor assigned"}


@router.delete("/{user_id}/advisor")
async def unassign_advisor(user_id: int, db: AsyncSession = Depends(get_db)):
    await db.execute(text(
        """
        UPDATE portfolio_tracker_schema.investor
        SET advisor_id = NULL
        WHERE user_id = :user_id
        """
    ), {"user_id": user_id})
    await db.commit()
    return {"message": "Advisor unassigned"}