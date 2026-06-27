""" Endpoints for WatchList and Watches management """

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.schemas import WatchListCreate, WatchListOut, WatchesAdd, WatchesOut, WatchListUpdate

router = APIRouter(prefix="/watchlists", tags=["Watch Lists"])

_WATCHLIST_SELECT = """
    SELECT list_id, owner_id, name, date_added
    FROM portfolio_tracker_schema.watch_list
"""


@router.get("", response_model=list[WatchListOut])
async def list_watchlists(db: AsyncSession = Depends(get_db)):
    result = await db.execute(text(_WATCHLIST_SELECT))
    return result.mappings().all()


@router.get("/user/{owner_id}", response_model=list[WatchListOut])
async def list_watchlists_by_user(owner_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        text(_WATCHLIST_SELECT + " WHERE owner_id = :owner_id"),
        {"owner_id": owner_id},
    )
    return result.mappings().all()


@router.get("/{list_id}", response_model=WatchListOut)
async def get_watchlist(list_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        text(_WATCHLIST_SELECT + " WHERE list_id = :id"),
        {"id": list_id},
    )
    wl = result.mappings().one_or_none()
    if not wl:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Watch list not found")
    return wl


@router.post("", response_model=WatchListOut, status_code=status.HTTP_201_CREATED)
async def create_watchlist(payload: WatchListCreate, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        text("""
            INSERT INTO portfolio_tracker_schema.watch_list (owner_id, name)
            VALUES (:owner_id, :name)
            RETURNING list_id, owner_id, name, date_added
        """),
        {"owner_id": payload.owner_id, "name": payload.name},
    )
    row = result.mappings().one()
    await db.commit()
    return row


@router.patch("/{list_id}", response_model=WatchListOut)
async def update_watchlist(list_id: int, payload: WatchListUpdate, db: AsyncSession = Depends(get_db)):
    check = await db.execute(
        text("SELECT 1 FROM portfolio_tracker_schema.watch_list WHERE list_id = :id"),
        {"id": list_id},
    )
    if not check.one_or_none():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Watch list not found")
    result = await db.execute(
        text("""
            UPDATE portfolio_tracker_schema.watch_list
            SET name     = COALESCE(:name, name),
                owner_id = COALESCE(:owner_id, owner_id)
            WHERE list_id = :id
            RETURNING list_id, owner_id, name, date_added
        """),
        {"id": list_id, "name": payload.name, "owner_id": payload.owner_id},
    )
    row = result.mappings().one()
    await db.commit()
    return row


@router.delete("/{list_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_watchlist(list_id: int, db: AsyncSession = Depends(get_db)):
    check = await db.execute(
        text("SELECT 1 FROM portfolio_tracker_schema.watch_list WHERE list_id = :id"),
        {"id": list_id},
    )
    if not check.one_or_none():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Watch list not found")

    await db.execute(
        text("DELETE FROM portfolio_tracker_schema.watches WHERE watch_list_id = :id"),
        {"id": list_id},
    )
    await db.execute(
        text("DELETE FROM portfolio_tracker_schema.watch_list WHERE list_id = :id"),
        {"id": list_id},
    )
    await db.commit()


# ── Watches (stocks inside a watchlist) ───────────────────────────────────────

@router.get("/{list_id}/stocks", response_model=list[WatchesOut])
async def list_watched_stocks(list_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        text("""
            SELECT w.watch_list_id,
                   w.ticker_symbol,
                   s.company_name,
                   s.exchange
            FROM portfolio_tracker_schema.watches w
            JOIN portfolio_tracker_schema.stock s ON w.ticker_symbol = s.ticker_symbol
            WHERE w.watch_list_id = :list_id
        """),
        {"list_id": list_id},
    )
    return result.mappings().all()


@router.post("/{list_id}/stocks", response_model=WatchesOut, status_code=status.HTTP_201_CREATED)
async def add_stock_to_watchlist(list_id: int, payload: WatchesAdd, db: AsyncSession = Depends(get_db)):
    ticker = payload.ticker_symbol.upper()
    check = await db.execute(
        text("""
            SELECT 1 FROM portfolio_tracker_schema.watches
            WHERE watch_list_id = :list_id AND ticker_symbol = :ticker
        """),
        {"list_id": list_id, "ticker": ticker},
    )
    if check.one_or_none():
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Stock already in watch list")
    await db.execute(
        text("""
            INSERT INTO portfolio_tracker_schema.watches (watch_list_id, ticker_symbol)
            VALUES (:list_id, :ticker)
        """),
        {"list_id": list_id, "ticker": ticker},
    )
    await db.commit()
    result = await db.execute(
        text("""
            SELECT w.watch_list_id,
                   w.ticker_symbol,
                   s.company_name,
                   s.exchange
            FROM portfolio_tracker_schema.watches w
            JOIN portfolio_tracker_schema.stock s ON w.ticker_symbol = s.ticker_symbol
            WHERE w.watch_list_id = :list_id AND w.ticker_symbol = :ticker
        """),
        {"list_id": list_id, "ticker": ticker},
    )
    return result.mappings().one()


@router.delete("/{list_id}/stocks/{ticker_symbol}", status_code=status.HTTP_204_NO_CONTENT)
async def remove_stock_from_watchlist(list_id: int, ticker_symbol: str, db: AsyncSession = Depends(get_db)):
    ticker = ticker_symbol.upper()
    check = await db.execute(
        text("""
            SELECT 1 FROM portfolio_tracker_schema.watches
            WHERE watch_list_id = :list_id AND ticker_symbol = :ticker
        """),
        {"list_id": list_id, "ticker": ticker},
    )
    if not check.one_or_none():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Stock not in watch list")
    await db.execute(
        text("""
            DELETE FROM portfolio_tracker_schema.watches
            WHERE watch_list_id = :list_id AND ticker_symbol = :ticker
        """),
        {"list_id": list_id, "ticker": ticker},
    )
    await db.commit()
