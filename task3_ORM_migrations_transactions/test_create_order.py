from database import SessionLocal
from models import Customer, Product, Order

db = SessionLocal()

try:
    customer = db.query(Customer).first()
    product = db.query(Product).first()

    if customer and product:
        order = Order(
            customer_id=customer.id,
            product_id=product.id,
            qty=2,
            total_amount=product.price * 2
        )

        db.add(order)
        db.commit()
        db.refresh(order)

        print("Order created successfully!")
        print("Order ID:", order.id)
        print("Customer:", customer.name)
        print("Product:", product.name)
        print("Quantity:", order.qty)
        print("Total:", order.total_amount)

    else:
        print("Customer or Product not found!")

except Exception as e:
    db.rollback()
    print("Error:", e)

finally:
    db.close()