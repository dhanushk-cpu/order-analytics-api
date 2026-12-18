from database import SessionLocal
from models import Product

db = SessionLocal()

try:
    product = Product(
        name="Rollback Test Product",
        price=1000,
        stock=5
    )

    db.add(product)

    # Send SQL to database without committing
    db.flush()

    print("Product added temporarily!")

    # Cancel the transaction
    db.rollback()

    print("Transaction rolled back!")

    # Check whether product exists
    result = db.query(Product).filter_by(
        name="Rollback Test Product"
    ).first()

    print("Product found:", result)

except Exception as e:
    db.rollback()
    print("Error:", e)

finally:
    db.close()