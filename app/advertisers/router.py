from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.advertisers.models import Advertiser
from app.advertisers.schemas import AdvertiserCreate, AdvertiserRead
from app.core.db import get_db

router = APIRouter(prefix="/advertisers", tags=["advertisers"])


@router.post("", response_model=AdvertiserRead, status_code=status.HTTP_201_CREATED)
def create_advertiser(
    payload: AdvertiserCreate, db: Annotated[Session, Depends(get_db)]
) -> Advertiser:
    advertiser = Advertiser(name=payload.name, contact_email=payload.contact_email)
    db.add(advertiser)
    try:
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT, detail="Advertiser name already exists"
        ) from exc
    return advertiser

@router.get("/{advertiser_id}", response_model=AdvertiserRead)
def get_advertiser(advertiser_id: int, db: Annotated[Session, Depends(get_db)]) -> Advertiser:
    advertiser = db.get(Advertiser, advertiser_id)
    if advertiser is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Advertiser not found")
    return advertiser