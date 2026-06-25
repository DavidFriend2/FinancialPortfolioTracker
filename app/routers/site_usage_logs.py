""" CRUD endpoints for SiteUsageLog """

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models import SiteUsageLog
from app.schemas import SiteUsageLogCreate, SiteUsageLogOut

router = APIRouter(prefix="/site-usage-logs", tags=["Site Usage Logs"])


@router.get("", response_model=list[SiteUsageLogOut])
async def list_site_usage_logs(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(SiteUsageLog).order_by(SiteUsageLog.date_time.desc()))
    return result.scalars().all()


@router.get("/user/{user_id}", response_model=list[SiteUsageLogOut])
async def list_logs_by_user(user_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(SiteUsageLog)
        .where(SiteUsageLog.user_id == user_id)
        .order_by(SiteUsageLog.date_time.desc())
    )
    return result.scalars().all()


@router.get("/{log_id}", response_model=SiteUsageLogOut)
async def get_site_usage_log(log_id: int, db: AsyncSession = Depends(get_db)):
    log = await db.get(SiteUsageLog, log_id)
    if not log:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Log not found")
    return log


@router.post("", response_model=SiteUsageLogOut, status_code=status.HTTP_201_CREATED)
async def create_site_usage_log(payload: SiteUsageLogCreate, db: AsyncSession = Depends(get_db)):
    log = SiteUsageLog(**payload.model_dump())
    db.add(log)
    await db.commit()
    await db.refresh(log)
    return log


@router.delete("/{log_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_site_usage_log(log_id: int, db: AsyncSession = Depends(get_db)):
    log = await db.get(SiteUsageLog, log_id)
    if not log:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Log not found")
    await db.delete(log)
    await db.commit()
