""" Endpoints for Site Usage Log management """

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.schemas import SiteUsageLogCreate, SiteUsageLogOut

router = APIRouter(prefix="/site-usage-logs", tags=["Site Usage Logs"])

_LOG_SELECT = """
    SELECT log_id, date_time, log_type, user_id, user_type
    FROM portfolio_tracker_schema.site_usage_log
"""


@router.get("", response_model=list[SiteUsageLogOut])
async def list_site_usage_logs(db: AsyncSession = Depends(get_db)):
    result = await db.execute(text(_LOG_SELECT + " ORDER BY date_time DESC"))
    return result.mappings().all()


@router.get("/user/{user_id}", response_model=list[SiteUsageLogOut])
async def list_logs_by_user(user_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        text(_LOG_SELECT + " WHERE user_id = :id ORDER BY date_time DESC"),
        {"id": user_id},
    )
    return result.mappings().all()


@router.get("/{log_id}", response_model=SiteUsageLogOut)
async def get_site_usage_log(log_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        text(_LOG_SELECT + " WHERE log_id = :id"),
        {"id": log_id},
    )
    log = result.mappings().one_or_none()
    if not log:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Log not found")
    return log


@router.post("", response_model=SiteUsageLogOut, status_code=status.HTTP_201_CREATED)
async def create_site_usage_log(payload: SiteUsageLogCreate, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        text("""
            INSERT INTO portfolio_tracker_schema.site_usage_log (log_type, user_id, user_type)
            VALUES (
                :log_type::portfolio_tracker_schema.log_type,
                :user_id,
                :user_type::portfolio_tracker_schema.user_type
            )
            RETURNING log_id, date_time, log_type, user_id, user_type
        """),
        {
            "log_type": payload.log_type.value,
            "user_id": payload.user_id,
            "user_type": payload.user_type.value,
        },
    )
    row = result.mappings().one()
    await db.commit()
    return row


@router.delete("/{log_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_site_usage_log(log_id: int, db: AsyncSession = Depends(get_db)):
    check = await db.execute(
        text("SELECT 1 FROM portfolio_tracker_schema.site_usage_log WHERE log_id = :id"),
        {"id": log_id},
    )
    if not check.one_or_none():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Log not found")
    await db.execute(
        text("DELETE FROM portfolio_tracker_schema.site_usage_log WHERE log_id = :id"),
        {"id": log_id},
    )
    await db.commit()
