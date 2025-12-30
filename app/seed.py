import logging
from decimal import Decimal

from sqlalchemy import select

from app.database import SessionLocal
from app.models import Furniture

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

INITIAL_FURNITURE = [
    {"name": "Dining Table", "price": Decimal("250.00"), "category": "table"},
    {"name": "Office Desk", "price": Decimal("150.00"), "category": "table"},
    {"name": "Coffee Table", "price": Decimal("80.00"), "category": "table"},
    {"name": "Dining Chair", "price": Decimal("45.00"), "category": "chair"},
    {"name": "Office Chair", "price": Decimal("120.00"), "category": "chair"},
    {"name": "Leather Sofa", "price": Decimal("850.00"), "category": "sofa"},
    {"name": "Sleeper Sofa", "price": Decimal("600.00"), "category": "sofa"},
    {"name": "Bookshelf", "price": Decimal("110.00"), "category": "storage"},
    {"name": "Wardrobe", "price": Decimal("450.00"), "category": "storage"},
]


def seed_db():
    with SessionLocal() as db:
        # Check if we already have data
        existing_count = db.scalar(select(Furniture))
        if existing_count:
            logger.info("Database already contains data, skipping seed.")
            return

        logger.info("Seeding database with initial furniture...")
        for item in INITIAL_FURNITURE:
            furniture = Furniture(**item)
            db.add(furniture)

        db.commit()
        logger.info("Database successfully seeded.")


if __name__ == "__main__":
    seed_db()
