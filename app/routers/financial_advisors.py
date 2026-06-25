""" Financial Advisor router """

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models import FinancialAdvisor
from app.schemas import FinancialAdvisorCreate, FinancialAdvisorResponse

router = APIRouter(prefix="/financial-advisors", tags=["Financial Advisors"])


@router.get("", response_model=list[FinancialAdvisorResponse])
async def get_financial_advisors(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(FinancialAdvisor))
    return result.scalars().all()


@router.get("/{user_id}", response_model=FinancialAdvisorResponse)
async def get_financial_advisor(user_id: int, db: AsyncSession = Depends(get_db)):
    advisor = await db.get(FinancialAdvisor, user_id)
    if not advisor:
        raise HTTPException(status_code=404, detail="Financial advisor not found")
    return advisor


@router.post("", response_model=FinancialAdvisorResponse, status_code=201)
async def create_financial_advisor(payload: FinancialAdvisorCreate, db: AsyncSession = Depends(get_db)):
    advisor = FinancialAdvisor(**payload.model_dump())
    db.add(advisor)
    await db.commit()
    await db.refresh(advisor)
    return advisor


@router.put("/{user_id}", response_model=FinancialAdvisorResponse)
async def update_financial_advisor(user_id: int, payload: FinancialAdvisorCreate, db: AsyncSession = Depends(get_db)):
    advisor = await db.get(FinancialAdvisor, user_id)
    if not advisor:
        raise HTTPException(status_code=404, detail="Financial advisor not found")
    for field, value in payload.model_dump().items():
        setattr(advisor, field, value)
    await db.commit()
    await db.refresh(advisor)
    return advisor


@router.delete("/{user_id}", status_code=204)
async def delete_financial_advisor(user_id: int, db: AsyncSession = Depends(get_db)):
    advisor = await db.get(FinancialAdvisor, user_id)
    if not advisor:
        raise HTTPException(status_code=404, detail="Financial advisor not found")
    await db.delete(advisor)
    await db.commit()
