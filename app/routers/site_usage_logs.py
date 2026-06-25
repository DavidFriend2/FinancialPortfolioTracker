""" Site Usage Log router """

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models import SiteUsageLog
from app.schemas import SiteUsageLogCreate, SiteUsageLogResponse

router = APIRouter(prefix="/site-usage-logs", tags=["Site Usage Logs"])


@router.get("", response_model=list[SiteUsageLogResponse])
async def get_site_usage_logs(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(SiteUsageLog))
    return result.scalars().all()


@router.get("/{log_id}", response_model=SiteUsageLogResponse)
async def get_site_usage_log(log_id: int, db: AsyncSession = Depends(get_db)):
    log = await db.get(SiteUsageLog, log_id)
    if not log:
        raise HTTPException(status_code=404, detail="Log not found")
    return log


@router.post("", response_model=SiteUsageLogResponse, status_code=201)
async def create_site_usage_log(payload: SiteUsageLogCreate, db: AsyncSession = Depends(get_db)):
    log = SiteUsageLog(**payload.model_dump())
    db.add(log)
    await db.commit()
    await db.refresh(log)
    return log


@router.delete("/{log_id}", status_code=204)
async def delete_site_usage_log(log_id: int, db: AsyncSession = Depends(get_db)):
    log = await db.get(SiteUsageLog, log_id)
    if not log:
        raise HTTPException(status_code=404, detail="Log not found")
    await db.delete(log)
    await db.commit()
