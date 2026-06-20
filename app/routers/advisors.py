""" CRUD endpoints for FinancialAdvisor """

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models.models import FinancialAdvisor
from app.schemas.schemas import FinancialAdvisorCreate, FinancialAdvisorOut

router = APIRouter(prefix="/advisors", tags=["Financial Advisors"])


@router.get("", response_model=list[FinancialAdvisorOut])
async def list_advisors(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(FinancialAdvisor))
    return result.scalars().all()


@router.get("/{license_no}", response_model=FinancialAdvisorOut)
async def get_advisor(license_no: int, db: AsyncSession = Depends(get_db)):
    advisor = await db.get(FinancialAdvisor, license_no)
    if not advisor:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Financial advisor not found")
    return advisor


@router.post("", response_model=FinancialAdvisorOut, status_code=status.HTTP_201_CREATED)
async def create_advisor(payload: FinancialAdvisorCreate, db: AsyncSession = Depends(get_db)):
    advisor = FinancialAdvisor(**payload.model_dump())
    db.add(advisor)
    await db.commit()
    await db.refresh(advisor)
    return advisor


@router.delete("/{license_no}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_advisor(license_no: int, db: AsyncSession = Depends(get_db)):
    advisor = await db.get(FinancialAdvisor, license_no)
    if not advisor:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Financial advisor not found")
    await db.delete(advisor)
    await db.commit()
