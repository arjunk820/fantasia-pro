import uuid
from datetime import datetime

from sqlalchemy import String, DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.database import Base


class Venue(Base):
    __tablename__ = "venues"

    # This ID comes from Supabase Auth — when a user signs up, Supabase creates
    # a UUID for them. We use that same UUID here so the venue is linked 1:1
    # with the auth user. No auto-generation needed.
    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True)

    venue_name: Mapped[str] = mapped_column(String(255))
    email: Mapped[str] = mapped_column(String(255), unique=True)
    admin_name: Mapped[str] = mapped_column(String(255))

    city: Mapped[str | None] = mapped_column(String(100))
    state: Mapped[str | None] = mapped_column(String(100))
    country: Mapped[str | None] = mapped_column(String(100))
    address: Mapped[str | None] = mapped_column(String(500))

    created_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow
    )

    # Relationships — access venue.djs or venue.bookings to get related records
    # TODO: Uncomment these once you've implemented the DJ and Booking models
    # djs = relationship("DJ", back_populates="venue")
    # bookings = relationship("Booking", back_populates="venue")
