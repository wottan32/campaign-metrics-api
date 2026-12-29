from sqlalchemy.orm import Mapped, mapped_column

from app.core.db import Base


class Advertiser(Base):
    __tablename__ = "advertisers"

    id: Mapped[int] = mapped_column(primary_key=True)