""" Investor router """

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models import Investor
from app.schemas import InvestorCreate, InvestorResponse

router = APIRouter(prefix="/investors", tags=["Investors"])


@router.get("", response_model=list[InvestorResponse])
async def get_investors(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Investor))
    return result.scalars().all()


@router.get("/{user_id}", response_model=InvestorResponse)
async def get_investor(user_id: int, db: AsyncSession = Depends(get_db)):
    investor = await db.get(Investor, user_id)
    if not investor:
        raise HTTPException(status_code=404, detail="Investor not found")
    return investor


@router.post("", response_model=InvestorResponse, status_code=201)
async def create_investor(payload: InvestorCreate, db: AsyncSession = Depends(get_db)):
    investor = Investor(**payload.model_dump())
    db.add(investor)
    await db.commit()
    await db.refresh(investor)
    return investor


@router.put("/{user_id}", response_model=InvestorResponse)
async def update_investor(user_id: int, payload: InvestorCreate, db: AsyncSession = Depends(get_db)):
    investor = await db.get(Investor, user_id)
    if not investor:
        raise HTTPException(status_code=404, detail="Investor not found")
    for field, value in payload.model_dump().items():
        setattr(investor, field, value)
    await db.commit()
    await db.refresh(investor)
    return investor


@router.delete("/{user_id}", status_code=204)
async def delete_investor(user_id: int, db: AsyncSession = Depends(get_db)):
    investor = await db.get(Investor, user_id)
    if not investor:
        raise HTTPException(status_code=404, detail="Investor not found")
    await db.delete(investor)
    await db.commit()
