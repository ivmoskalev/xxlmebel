from decimal import Decimal

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from app.database import get_db
from app.email import send_order_confirmation_email
from app.logging_config import get_logger
from app.models import Furniture, Order, OrderItem
from app.schemas import OrderCreate, OrderOut

logger = get_logger(__name__)
router = APIRouter(prefix="/orders", tags=["orders"])


@router.post("/", response_model=OrderOut, status_code=201)
def create_order(
    order_data: OrderCreate,
    db: Session = Depends(get_db),
) -> Order:
    logger.info(f"Creating order for {order_data.email} with {len(order_data.furniture_ids)} items")

    if not order_data.furniture_ids:
        logger.warning(f"Order creation failed for {order_data.email}: empty furniture list")
        raise HTTPException(status_code=400, detail="Order must contain at least one item")

    furniture_items = list(
        db.scalars(select(Furniture).where(Furniture.id.in_(order_data.furniture_ids))).all()
    )

    if len(furniture_items) != len(order_data.furniture_ids):
        logger.warning(
            f"Order creation failed for {order_data.email}: "
            f"some furniture items not found (requested: {order_data.furniture_ids})"
        )
        raise HTTPException(status_code=400, detail="Some furniture items not found")

    # Calculate total in Python (as per requirements)
    total = sum((item.price for item in furniture_items), start=Decimal("0"))

    order = Order(email=order_data.email, total=total)
    db.add(order)
    db.flush()

    for furniture_id in order_data.furniture_ids:
        order_item = OrderItem(order_id=order.id, furniture_id=furniture_id)
        db.add(order_item)

    db.commit()

    # Refresh with loaded relationships
    result = db.scalar(
        select(Order)
        .options(joinedload(Order.items).joinedload(OrderItem.furniture))
        .where(Order.id == order.id)
    )
    if result is None:
        logger.error(f"Failed to retrieve created order for {order_data.email}")
        raise HTTPException(status_code=500, detail="Failed to retrieve created order")

    logger.info(f"Order {result.id} created successfully for {order_data.email} (total: {total})")

    # Send order confirmation email
    items_for_email = [(item.furniture.name, item.furniture.price) for item in result.items]
    send_order_confirmation_email(
        customer_email=order_data.email,
        order_id=result.id,
        items=items_for_email,
        total=total,
    )

    return result


@router.get("/", response_model=list[OrderOut])
def list_orders(
    email: str,
    db: Session = Depends(get_db),
) -> list[Order]:
    logger.info(f"Fetching orders for {email}")

    orders = (
        db.scalars(
            select(Order)
            .options(joinedload(Order.items).joinedload(OrderItem.furniture))
            .where(Order.email == email)
            .order_by(Order.created_at.desc())
        )
        .unique()
        .all()
    )

    logger.info(f"Found {len(orders)} orders for {email}")
    return list(orders)
