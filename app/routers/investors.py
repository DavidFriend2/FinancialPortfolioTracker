""" CRUD endpoints for Investor """

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models.models import Investor
from app.schemas.schemas import InvestorCreate, InvestorUpdate, InvestorOut

router = APIRouter(prefix="/investors", tags=["Investors"])


@router.get("", response_model=list[InvestorOut])
async def list_investors(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Investor))
    return result.scalars().all()


@router.get("/{user_id}", response_model=InvestorOut)
async def get_investor(user_id: int, db: AsyncSession = Depends(get_db)):
    investor = await db.get(Investor, user_id)
    if not investor:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Investor not found")
    return investor


@router.post("", response_model=InvestorOut, status_code=status.HTTP_201_CREATED)
async def create_investor(payload: InvestorCreate, db: AsyncSession = Depends(get_db)):
    investor = Investor(**payload.model_dump())
    db.add(investor)
    await db.commit()
    await db.refresh(investor)
    return investor


@router.patch("/{user_id}", response_model=InvestorOut)
async def update_investor(user_id: int, payload: InvestorUpdate, db: AsyncSession = Depends(get_db)):
    investor = await db.get(Investor, user_id)
    if not investor:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Investor not found")
    for field, value in payload.model_dump(exclude_none=True).items():
        setattr(investor, field, value)
    await db.commit()
    await db.refresh(investor)
    return investor


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_investor(user_id: int, db: AsyncSession = Depends(get_db)):
    investor = await db.get(Investor, user_id)
    if not investor:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Investor not found")
    await db.delete(investor)
    await db.commit()
