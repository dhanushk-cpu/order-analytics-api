from database import SessionLocal
from models import Customer

db = SessionLocal()

try:
    customers = db.query(Customer).all()

    for customer in customers:
        print("Customer:", customer.name)

        for order in customer.orders:
            print("Order ID:", order.id)
            print("Product:", order.product.name)
            print("Quantity:", order.qty)
            print("Total:", order.total_amount)

except Exception as e:
    print("Error:", e)

finally:
    db.close()