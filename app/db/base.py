"""SQLAlchemy base model and common utilities."""

from datetime import datetime
from uuid import UUID, uuid4

from sqlalchemy import DateTime, ForeignKey, func
from sqlalchemy.dialects.postgresql import UUID as PG_UUID
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    """Base class for all models."""

    pass


class TimestampMixin:
    """Mixin for created_at and updated_at timestamps."""

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )


# UUID primary key column definition for reuse
def uuid_pk() -> Mapped[UUID]:
    """UUID primary key column."""
    return mapped_column(
        PG_UUID(as_uuid=True),
        primary_key=True,
        default=uuid4,
        nullable=False,
    )


# Foreign key column definition for UUID references
def uuid_fk(table_name: str, *, nullable: bool = False, index: bool = True) -> Mapped[UUID | None]:
    """UUID foreign key column."""
    return mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey(table_name),
        nullable=nullable,
        index=index,
    )