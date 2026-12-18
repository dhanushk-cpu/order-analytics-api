from database import SessionLocal
from models import Customer

db = SessionLocal()

try:
    customer = Customer(
        name="Test User",
        email="testuser@gmail.com"
    )

    db.add(customer)

    # Save transaction
    db.commit()

    print("Transaction committed successfully!")

except Exception as e:

    # Cancel transaction if error occurs
    db.rollback()

    print("Transaction failed!")
    print("Error:", e)

finally:
    db.close()