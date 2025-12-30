from datetime import datetime, timezone
from decimal import Decimal

from sqlalchemy import ForeignKey, Index, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


def _get_utc_now() -> datetime:
    """Get current UTC datetime."""
    return datetime.now(timezone.utc)  # noqa: UP017


class Furniture(Base):
    __tablename__ = "furniture"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(255))
    price: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    category: Mapped[str] = mapped_column(String(100), index=True)


class Order(Base):
    __tablename__ = "orders"

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(255), index=True)
    total: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    created_at: Mapped[datetime] = mapped_column(default=_get_utc_now)

    items: Mapped[list["OrderItem"]] = relationship(back_populates="order")


class OrderItem(Base):
    __tablename__ = "order_items"

    id: Mapped[int] = mapped_column(primary_key=True)
    order_id: Mapped[int] = mapped_column(ForeignKey("orders.id"))
    furniture_id: Mapped[int] = mapped_column(ForeignKey("furniture.id"))

    order: Mapped["Order"] = relationship(back_populates="items")
    furniture: Mapped["Furniture"] = relationship()


Index("ix_order_items_order_id", OrderItem.order_id)
