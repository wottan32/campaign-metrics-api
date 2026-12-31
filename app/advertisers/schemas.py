from datetime import datetime

from pydantic import BaseModel, ConfigDict


class AdvertiserCreate(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    contact_email: str | None = None


class AdvertiserRead(BaseModel):
    id: int
    name: str
    contact_email: str | None
    is_activer: bool
    created_at: datetime
