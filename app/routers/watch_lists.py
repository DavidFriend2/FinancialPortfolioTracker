""" CRUD endpoints for WatchList and Watches """

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models import WatchList, Watches
from app.schemas import WatchListCreate, WatchListOut, WatchesAdd, WatchesOut, WatchListUpdate

router = APIRouter(prefix="/watchlists", tags=["Watch Lists"])


@router.get("", response_model=list[WatchListOut])
async def list_watchlists(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(WatchList))
    return result.scalars().all()


@router.get("/user/{owner_id}", response_model=list[WatchListOut])
async def list_watchlists_by_user(owner_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(WatchList).where(WatchList.owner_id == owner_id))
    return result.scalars().all()


@router.get("/{list_id}", response_model=WatchListOut)
async def get_watchlist(list_id: int, db: AsyncSession = Depends(get_db)):
    wl = await db.get(WatchList, list_id)
    if not wl:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Watch list not found")
    return wl


@router.post("", response_model=WatchListOut, status_code=status.HTTP_201_CREATED)
async def create_watchlist(payload: WatchListCreate, db: AsyncSession = Depends(get_db)):
    wl = WatchList(**payload.model_dump())
    db.add(wl)
    await db.commit()
    await db.refresh(wl)
    return wl

@router.patch("/{list_id}", response_model=WatchListOut)
async def update_watchlist(list_id: int, payload: WatchListUpdate, db: AsyncSession = Depends(get_db)):
    watchlist = await db.get(WatchList, list_id)
    if not watchlist:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Watch List not found")
    for field, value in payload.model_dump(exclude_none=True).items():
        setattr(watchlist, field, value)
    await db.commit()
    await db.refresh(watchlist)
    return watchlist

@router.delete("/{list_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_watchlist(list_id: int, db: AsyncSession = Depends(get_db)):
    wl = await db.get(WatchList, list_id)
    if not wl:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Watch list not found")
    await db.delete(wl)
    await db.commit()


# ── Watches (stocks inside a watchlist) ───────────────────────────────────────

@router.get("/{list_id}/stocks", response_model=list[WatchesOut])
async def list_watched_stocks(list_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Watches).where(Watches.watch_list_id == list_id))
    return result.scalars().all()


@router.post("/{list_id}/stocks", response_model=WatchesOut, status_code=status.HTTP_201_CREATED)
async def add_stock_to_watchlist(list_id: int, payload: WatchesAdd, db: AsyncSession = Depends(get_db)):
    existing = await db.get(Watches, (list_id, payload.ticker_symbol.upper()))
    if existing:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Stock already in watch list")
    entry = Watches(watch_list_id=list_id, ticker_symbol=payload.ticker_symbol.upper())
    db.add(entry)
    await db.commit()
    await db.refresh(entry)
    return entry


@router.delete("/{list_id}/stocks/{ticker_symbol}", status_code=status.HTTP_204_NO_CONTENT)
async def remove_stock_from_watchlist(list_id: int, ticker_symbol: str, db: AsyncSession = Depends(get_db)):
    entry = await db.get(Watches, (list_id, ticker_symbol.upper()))
    if not entry:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Stock not in watch list")
    await db.delete(entry)
    await db.commit()
