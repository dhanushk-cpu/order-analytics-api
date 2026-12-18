from sqlalchemy import (
    Column,
    Integer,
    String,
    ForeignKey,
    Numeric
)
from sqlalchemy.orm import relationship

from database import Base


# Customer model
class Customer(Base):
    __tablename__= "customers_orm"

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True)

    orders = relationship(
        "Order",
        back_populates="customer"
    )


# Product model
class Product(Base):
    __tablename__ = "products_orm"

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    price = Column(Numeric(10, 2), nullable=False)
    stock = Column(Integer, nullable=False)


# Order model
class Order(Base):
    __tablename__ = "orders_orm"

    id = Column(Integer, primary_key=True)

    customer_id = Column(
        Integer,
        ForeignKey("customers_orm.id"),
        nullable=False
    )

    product_id = Column(
        Integer,
        ForeignKey("products_orm.id"),
        nullable=False
    )

    qty = Column(Integer, nullable=False)
    total_amount = Column(Numeric(10, 2), nullable=False)

    customer = relationship(
        "Customer",
        back_populates="orders"
    )

    product = relationship("Product")