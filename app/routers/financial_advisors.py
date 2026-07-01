""" Endpoints for Financial Advisor management """

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.routers.users import create_user
from app.schemas import FinancialAdvisorCreate, FinancialAdvisorOut, InvestorOut, UserCreate

router = APIRouter(prefix="/financial-advisors", tags=["Financial Advisors"])

_ADVISOR_SELECT = """
                  SELECT fa.user_id,
                         fa.license_no,
                         u.username,
                         u.email
                  FROM portfolio_tracker_schema.financial_advisor fa
                           JOIN portfolio_tracker_schema."user" u ON fa.user_id = u.user_id \
                  """


@router.get("", response_model=list[FinancialAdvisorOut])
async def list_financial_advisors(db: AsyncSession = Depends(get_db)):
    result = await db.execute(text(_ADVISOR_SELECT))
    return result.mappings().all()


@router.get("/{user_id}", response_model=FinancialAdvisorOut)
async def get_financial_advisor(user_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        text(_ADVISOR_SELECT + " WHERE fa.user_id = :id"),
        {"id": user_id},
    )
    advisor = result.mappings().one_or_none()
    if not advisor:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Financial advisor not found")
    return advisor


@router.get("/{user_id}/clients", response_model=list[InvestorOut])
async def list_advisor_clients(user_id: int, db: AsyncSession = Depends(get_db)):
    """Returns all investors currently advised by this financial advisor."""
    check = await db.execute(
        text("SELECT 1 FROM portfolio_tracker_schema.financial_advisor WHERE user_id = :id"),
        {"id": user_id},
    )
    if not check.one_or_none():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Financial advisor not found")
    result = await db.execute(
        text("""
             SELECT i.user_id,
                    i.advisor_id,
                    u.username,
                    u.email
             FROM portfolio_tracker_schema.investor i
                      JOIN portfolio_tracker_schema."user" u ON i.user_id = u.user_id
             WHERE i.advisor_id = :advisor_id
             """),
        {"advisor_id": user_id},
    )
    return result.mappings().all()


@router.post("", response_model=FinancialAdvisorOut, status_code=status.HTTP_201_CREATED)
async def create_financial_advisor(payload: FinancialAdvisorCreate, db: AsyncSession = Depends(get_db)):
    try:
        async with db.begin():
            license_no_check = await db.execute(
                text('SELECT * FROM portfolio_tracker_schema.financial_advisor WHERE license_no = :license_no'),
                {"license_no": payload.license_no}
            )
            if license_no_check.one_or_none():
                raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="License number already in use")

            user_id = await create_user(
                UserCreate(
                    username=payload.username,
                    email=payload.email,
                    password=payload.password
                ), db)
            await db.execute(text(
                """
                INSERT INTO portfolio_tracker_schema.financial_advisor (user_id, license_no)
                VALUES (:user_id, :license_no)
                """
            ), {"user_id": user_id, "license_no": payload.license_no})
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

    result = await db.execute(
        text(_ADVISOR_SELECT + " WHERE fa.user_id = :id"),
        {"id": user_id},
    )
    return result.mappings().one()


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_financial_advisor(user_id: int, db: AsyncSession = Depends(get_db)):
    check = await db.execute(
        text("SELECT 1 FROM portfolio_tracker_schema.financial_advisor WHERE user_id = :id"),
        {"id": user_id},
    )
    if not check.one_or_none():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Financial advisor not found")

    # Unlink all clients before removing the advisor record
    await db.execute(
        text("UPDATE portfolio_tracker_schema.investor SET advisor_id = NULL WHERE advisor_id = :id"),
        {"id": user_id},
    )
    await db.execute(
        text("DELETE FROM portfolio_tracker_schema.financial_advisor WHERE user_id = :id"),
        {"id": user_id},
    )
    await db.commit()
