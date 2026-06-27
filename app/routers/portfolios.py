""" Endpoints for Portfolio management """

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.schemas import PortfolioCreate, PortfolioUpdate, PortfolioOut

router = APIRouter(prefix="/portfolios", tags=["Portfolios"])

_PORTFOLIO_SELECT = """
    SELECT p.portfolio_id,
           p.name,
           p.cash_balance,
           p.type,
           p.owner_id,
           u.username AS owner_username
    FROM portfolio_tracker_schema.portfolio p
    JOIN portfolio_tracker_schema."user" u ON p.owner_id = u.user_id
"""


@router.get("", response_model=list[PortfolioOut])
async def list_portfolios(db: AsyncSession = Depends(get_db)):
    result = await db.execute(text(_PORTFOLIO_SELECT))
    return result.mappings().all()


@router.get("/investor/{owner_id}", response_model=list[PortfolioOut])
async def list_portfolios_by_investor(owner_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        text(_PORTFOLIO_SELECT + " WHERE p.owner_id = :owner_id"),
        {"owner_id": owner_id},
    )
    return result.mappings().all()


@router.get("/{portfolio_id}", response_model=PortfolioOut)
async def get_portfolio(portfolio_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        text(_PORTFOLIO_SELECT + " WHERE p.portfolio_id = :id"),
        {"id": portfolio_id},
    )
    portfolio = result.mappings().one_or_none()
    if not portfolio:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Portfolio not found")
    return portfolio


@router.post("", response_model=PortfolioOut, status_code=status.HTTP_201_CREATED)
async def create_portfolio(payload: PortfolioCreate, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        text("""
            INSERT INTO portfolio_tracker_schema.portfolio (name, cash_balance, type, owner_id)
            VALUES (:name, :cash_balance, CAST(:type AS portfolio_tracker_schema.portfolio_type), :owner_id)
            RETURNING portfolio_id
        """),
        {
            "name": payload.name,
            "cash_balance": payload.cash_balance,
            "type": payload.type.value,
            "owner_id": payload.owner_id,
        },
    )
    new_id = result.scalar_one()
    await db.commit()
    result = await db.execute(
        text(_PORTFOLIO_SELECT + " WHERE p.portfolio_id = :id"),
        {"id": new_id},
    )
    return result.mappings().one()


@router.patch("/{portfolio_id}", response_model=PortfolioOut)
async def update_portfolio(portfolio_id: int, payload: PortfolioUpdate, db: AsyncSession = Depends(get_db)):
    check = await db.execute(
        text("SELECT 1 FROM portfolio_tracker_schema.portfolio WHERE portfolio_id = :id"),
        {"id": portfolio_id},
    )
    if not check.one_or_none():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Portfolio not found")
    await db.execute(
        text("""
            UPDATE portfolio_tracker_schema.portfolio
            SET name         = COALESCE(:name, name),
                cash_balance = COALESCE(:cash_balance, cash_balance),
                type         = COALESCE(CAST(:type AS portfolio_tracker_schema.portfolio_type), type)
            WHERE portfolio_id = :id
        """),
        {
            "id": portfolio_id,
            "name": payload.name,
            "cash_balance": payload.cash_balance,
            "type": payload.type.value if payload.type else None,
        },
    )
    await db.commit()
    result = await db.execute(
        text(_PORTFOLIO_SELECT + " WHERE p.portfolio_id = :id"),
        {"id": portfolio_id},
    )
    return result.mappings().one()


@router.delete("/{portfolio_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_portfolio(portfolio_id: int, db: AsyncSession = Depends(get_db)):
    check = await db.execute(
        text("SELECT 1 FROM portfolio_tracker_schema.portfolio WHERE portfolio_id = :id"),
        {"id": portfolio_id},
    )
    if not check.one_or_none():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Portfolio not found")

    await db.execute(
        text("DELETE FROM portfolio_tracker_schema.transaction WHERE portfolio_id = :id"),
        {"id": portfolio_id},
    )
    await db.execute(
        text("DELETE FROM portfolio_tracker_schema.portfolio WHERE portfolio_id = :id"),
        {"id": portfolio_id},
    )
    await db.commit()
