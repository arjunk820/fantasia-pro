import uuid
from datetime import date, time, datetime
from decimal import Decimal

from sqlalchemy import String, Date, Time, DateTime, Numeric, Text, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.database import Base


class Booking(Base):
    __tablename__ = "bookings"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    venue_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("venues.id")
    )
    dj_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("djs.id")
    )

    date: Mapped[date] = mapped_column(Date)
    start_time: Mapped[time | None] = mapped_column(Time)
    end_time: Mapped[time | None] = mapped_column(Time)

    fee: Mapped[Decimal] = mapped_column(Numeric(10, 2))

    # "pending" → "approved" → "paid"
    status: Mapped[str] = mapped_column(String(20), default="pending")

    notes: Mapped[str | None] = mapped_column(Text)

    created_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow
    )
    approved_at: Mapped[datetime | None] = mapped_column(DateTime)
    paid_at: Mapped[datetime | None] = mapped_column(DateTime)
    stripe_transfer_id: Mapped[str | None] = mapped_column(String(255))

    # Relationships
    # TODO: Uncomment once you're ready to wire up relationships
    # venue = relationship("Venue", back_populates="bookings")
    # dj = relationship("DJ", back_populates="bookings")
