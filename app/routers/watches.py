""" Watches (watch list entries) router """

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models import Watches
from app.schemas import WatchesCreate, WatchesResponse

router = APIRouter(prefix="/watches", tags=["Watches"])


@router.get("", response_model=list[WatchesResponse])
async def get_watches(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Watches))
    return result.scalars().all()


@router.get("/{watch_list_id}", response_model=list[WatchesResponse])
async def get_watches_by_list(watch_list_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Watches).where(Watches.watch_list_id == watch_list_id))
    return result.scalars().all()


@router.post("", response_model=WatchesResponse, status_code=201)
async def add_watch(payload: WatchesCreate, db: AsyncSession = Depends(get_db)):
    existing = await db.get(Watches, (payload.watch_list_id, payload.ticker_symbol))
    if existing:
        raise HTTPException(status_code=409, detail="Stock already in watch list")
    watch = Watches(**payload.model_dump())
    db.add(watch)
    await db.commit()
    await db.refresh(watch)
    return watch


@router.delete("/{watch_list_id}/{ticker_symbol}", status_code=204)
async def remove_watch(watch_list_id: int, ticker_symbol: str, db: AsyncSession = Depends(get_db)):
    watch = await db.get(Watches, (watch_list_id, ticker_symbol))
    if not watch:
        raise HTTPException(status_code=404, detail="Watch entry not found")
    await db.delete(watch)
    await db.commit()
