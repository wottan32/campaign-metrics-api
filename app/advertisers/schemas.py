from datetime import datetime

from pydantic import BaseModel, ConfigDict


class AdvertiserCreate(BaseModel):
    name: str
    contact_email: str | None = None


class AdvertiserRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    contact_email: str | None
    is_active: bool
    created_at: datetime
