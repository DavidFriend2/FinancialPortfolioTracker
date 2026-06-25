""" CRUD endpoints for FinancialAdvisor """

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models import FinancialAdvisor
from app.schemas import FinancialAdvisorCreate, FinancialAdvisorOut

router = APIRouter(prefix="/financial-advisors", tags=["Financial Advisors"])


@router.get("", response_model=list[FinancialAdvisorOut])
async def list_financial_advisors(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(FinancialAdvisor))
    return result.scalars().all()


@router.get("/{user_id}", response_model=FinancialAdvisorOut)
async def get_financial_advisor(user_id: int, db: AsyncSession = Depends(get_db)):
    advisor = await db.get(FinancialAdvisor, user_id)
    if not advisor:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Financial advisor not found")
    return advisor


@router.post("", response_model=FinancialAdvisorOut, status_code=status.HTTP_201_CREATED)
async def create_financial_advisor(payload: FinancialAdvisorCreate, db: AsyncSession = Depends(get_db)):
    advisor = FinancialAdvisor(**payload.model_dump())
    db.add(advisor)
    await db.commit()
    await db.refresh(advisor)
    return advisor


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_financial_advisor(user_id: int, db: AsyncSession = Depends(get_db)):
    advisor = await db.get(FinancialAdvisor, user_id)
    if not advisor:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Financial advisor not found")
    await db.delete(advisor)
    await db.commit()
