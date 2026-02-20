# Import all models here so that Base.metadata picks them up
# (needed for Alembic migrations to auto-detect tables)
from backend.models.venue import Venue
from backend.models.dj import DJ
from backend.models.booking import Booking
