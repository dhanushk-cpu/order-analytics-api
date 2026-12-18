from database import SessionLocal
from models import Product

db = SessionLocal()

try:
    # Create a product
    new_product = Product(
        name="Laptop",
        price=50000,
        stock=10
    )

    db.add(new_product)

    # Save changes permanently
    db.commit()

    db.refresh(new_product)

    print("Product added successfully!")
    print("Product ID:", new_product.id)
    print("Product Name:", new_product.name)

except Exception as e:

    # Undo changes if an error occurs
    db.rollback()

    print("Error occurred:", e)

finally:

    db.close()