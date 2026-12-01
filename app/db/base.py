from datetime import datetime



from sqlalchemy import func
from sqlalchemy.orm import Mapped, DeclarativeBase, mapped_column
from sqlalchemy.sql.sqltypes import DateTime

class Base(DeclarativeBase):		
	"""Base class for all declarative models."""

class TimestampMixin:
	"""Mixin class for adding timestamp columns to models."""
	created_at: Mapped[datetime] = mapped_column(
		DateTime(timezone=True), server_default=func.now()
	)
	updated_at: Mapped[datetime] = mapped_column(
		DateTime(timezone=True), server_default=func.now()
	)

