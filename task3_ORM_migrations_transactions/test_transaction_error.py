from database import SessionLocal
from models import Order

db = SessionLocal()

try:
    order = Order(
        customer_id=99999,
        product_id=99999,
        qty=2,
        total_amount=1000
    )

    db.add(order)
    db.commit()

    print("Order created!")

except Exception as e:
    db.rollback()
    print("Transaction failed!")
    print("Changes rolled back!")

finally:
    db.close()