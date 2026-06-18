""" Database connection test router """

from fastapi import APIRouter, Depends
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import SQLAlchemyError

from app.database import get_db

router = APIRouter(prefix='/db-connection', tags=['Database Connection'])

# Test the database connection
@router.get("")
async def test_db_connection(db: AsyncSession = Depends(get_db)):
    try:
        (await db.execute(text('SELECT 1'))).scalar()
        db_connected = True
    except SQLAlchemyError:
        db_connected = False
    return {'db_connected': db_connected}
