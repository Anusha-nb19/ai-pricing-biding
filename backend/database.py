from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()


class Customer(db.Model):
    __tablename__ = "customers"

    customer_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    customer_name = db.Column(db.String(200), nullable=False)
    customer_type = db.Column(db.Enum("New", "Regular"), nullable=False, default="New")
    total_orders = db.Column(db.Integer, default=0)
    discount_percentage = db.Column(db.Float, default=0.0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def to_dict(self):
        return {
            "customer_id": self.customer_id,
            "customer_name": self.customer_name,
            "customer_type": self.customer_type,
            "total_orders": self.total_orders,
            "discount_percentage": self.discount_percentage,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
        }


class Order(db.Model):
    __tablename__ = "orders"

    order_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    customer_type = db.Column(db.Enum("New", "Regular"), nullable=False)
    ram = db.Column(db.String(20), nullable=False)
    processor = db.Column(db.String(50), nullable=False)
    storage = db.Column(db.String(50), nullable=False)
    screen_size = db.Column(db.String(20), nullable=False)
    display_type = db.Column(db.String(20), nullable=False)
    graphics = db.Column(db.String(50), nullable=False)
    battery = db.Column(db.String(20), nullable=False)
    operating_system = db.Column(db.String(50), nullable=False)
    brand = db.Column(db.String(50), nullable=False)
    warranty = db.Column(db.String(20), nullable=False)
    price = db.Column(db.Float, nullable=False)
    order_date = db.Column(db.Date, default=datetime.utcnow().date)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            "order_id": self.order_id,
            "customer_type": self.customer_type,
            "ram": self.ram,
            "processor": self.processor,
            "storage": self.storage,
            "screen_size": self.screen_size,
            "display_type": self.display_type,
            "graphics": self.graphics,
            "battery": self.battery,
            "operating_system": self.operating_system,
            "brand": self.brand,
            "warranty": self.warranty,
            "price": self.price,
            "order_date": self.order_date.isoformat() if self.order_date else None,
            "created_at": self.created_at.isoformat() if self.created_at else None,
        }
