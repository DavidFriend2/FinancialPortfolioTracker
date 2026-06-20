""" CRUD endpoints for Administrator """

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models.models import Administrator
from app.schemas.schemas import AdminCreate, AdminUpdate, AdminOut

router = APIRouter(prefix="/admins", tags=["Administrators"])


@router.get("", response_model=list[AdminOut])
async def list_admins(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Administrator))
    return result.scalars().all()


@router.get("/{admin_id}", response_model=AdminOut)
async def get_admin(admin_id: int, db: AsyncSession = Depends(get_db)):
    admin = await db.get(Administrator, admin_id)
    if not admin:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Administrator not found")
    return admin


@router.post("", response_model=AdminOut, status_code=status.HTTP_201_CREATED)
async def create_admin(payload: AdminCreate, db: AsyncSession = Depends(get_db)):
    admin = Administrator(**payload.model_dump())
    db.add(admin)
    await db.commit()
    await db.refresh(admin)
    return admin


@router.patch("/{admin_id}", response_model=AdminOut)
async def update_admin(admin_id: int, payload: AdminUpdate, db: AsyncSession = Depends(get_db)):
    admin = await db.get(Administrator, admin_id)
    if not admin:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Administrator not found")
    for field, value in payload.model_dump(exclude_none=True).items():
        setattr(admin, field, value)
    await db.commit()
    await db.refresh(admin)
    return admin


@router.delete("/{admin_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_admin(admin_id: int, db: AsyncSession = Depends(get_db)):
    admin = await db.get(Administrator, admin_id)
    if not admin:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Administrator not found")
    await db.delete(admin)
    await db.commit()
