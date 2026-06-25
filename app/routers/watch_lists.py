""" Watch List router """

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models import WatchList
from app.schemas import WatchListCreate, WatchListUpdate, WatchListResponse

router = APIRouter(prefix="/watch-lists", tags=["Watch Lists"])


@router.get("", response_model=list[WatchListResponse])
async def get_watch_lists(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(WatchList))
    return result.scalars().all()


@router.get("/{list_id}", response_model=WatchListResponse)
async def get_watch_list(list_id: int, db: AsyncSession = Depends(get_db)):
    watch_list = await db.get(WatchList, list_id)
    if not watch_list:
        raise HTTPException(status_code=404, detail="Watch list not found")
    return watch_list


@router.post("", response_model=WatchListResponse, status_code=201)
async def create_watch_list(payload: WatchListCreate, db: AsyncSession = Depends(get_db)):
    watch_list = WatchList(**payload.model_dump())
    db.add(watch_list)
    await db.commit()
    await db.refresh(watch_list)
    return watch_list


@router.patch("/{list_id}", response_model=WatchListResponse)
async def update_watch_list(list_id: int, payload: WatchListUpdate, db: AsyncSession = Depends(get_db)):
    watch_list = await db.get(WatchList, list_id)
    if not watch_list:
        raise HTTPException(status_code=404, detail="Watch list not found")
    for field, value in payload.model_dump(exclude_none=True).items():
        setattr(watch_list, field, value)
    await db.commit()
    await db.refresh(watch_list)
    return watch_list


@router.delete("/{list_id}", status_code=204)
async def delete_watch_list(list_id: int, db: AsyncSession = Depends(get_db)):
    watch_list = await db.get(WatchList, list_id)
    if not watch_list:
        raise HTTPException(status_code=404, detail="Watch list not found")
    await db.delete(watch_list)
    await db.commit()
