"""
AI Configuration Pricing System — Flask Backend
Entry point: python app.py
"""
import os
from flask import Flask, jsonify
from flask_cors import CORS

from config import Config
from database import db
from routes.auth import auth_bp
from routes.pricing import pricing_bp
from routes.orders import orders_bp
from routes.customers import customers_bp


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # ── CORS ──────────────────────────────────────────────────────────────────
    CORS(
        app,
        resources={r"/api/*": {"origins": config_class.CORS_ORIGINS}},
        supports_credentials=True,
        allow_headers=["Content-Type", "Authorization"],
        methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    )

    # ── Database ──────────────────────────────────────────────────────────────
    db.init_app(app)

    # ── Blueprints ────────────────────────────────────────────────────────────
    app.register_blueprint(auth_bp, url_prefix="/api")
    app.register_blueprint(pricing_bp, url_prefix="/api")
    app.register_blueprint(orders_bp, url_prefix="/api")
    app.register_blueprint(customers_bp, url_prefix="/api")

    # ── Health check ──────────────────────────────────────────────────────────
    @app.route("/api/health", methods=["GET"])
    def health():
        return jsonify({"status": "ok", "service": "AI Pricing System"}), 200

    # ── Global error handlers ─────────────────────────────────────────────────
    @app.errorhandler(404)
    def not_found(e):
        return jsonify({"success": False, "error": str(e)}), 404

    @app.errorhandler(405)
    def method_not_allowed(e):
        return jsonify({"success": False, "error": "Method not allowed"}), 405

    @app.errorhandler(500)
    def internal_error(e):
        return jsonify({"success": False, "error": "Internal server error"}), 500

    # ── Create tables if they don't exist ─────────────────────────────────────
    with app.app_context():
        try:
            db.create_all()
            _seed_demo_data(app)
        except Exception as ex:
            app.logger.warning(f"DB init skipped (MySQL may not be running): {ex}")

    return app


def _seed_demo_data(app):
    """Insert sample orders and customers if tables are empty."""
    from database import Customer, Order
    from datetime import date

    if Customer.query.count() == 0:
        sample_customers = [
            Customer(customer_name="Acme Corporation", customer_type="Regular", total_orders=42, discount_percentage=12),
            Customer(customer_name="Stellar Tech Pvt Ltd", customer_type="Regular", total_orders=28, discount_percentage=10),
            Customer(customer_name="Northwind Traders", customer_type="New", total_orders=3, discount_percentage=2),
            Customer(customer_name="Globex Industries", customer_type="Regular", total_orders=67, discount_percentage=15),
            Customer(customer_name="Initech Solutions", customer_type="New", total_orders=1, discount_percentage=0),
            Customer(customer_name="Umbrella Systems", customer_type="Regular", total_orders=19, discount_percentage=8),
            Customer(customer_name="Wayne Enterprises", customer_type="Regular", total_orders=88, discount_percentage=18),
            Customer(customer_name="Pied Piper Inc", customer_type="New", total_orders=4, discount_percentage=3),
        ]
        db.session.bulk_save_objects(sample_customers)
        db.session.commit()
        app.logger.info("Seeded sample customers")

    if Order.query.count() == 0:
        sample_orders = [
            Order(customer_type="Regular", ram="16GB", processor="Intel i7", storage="512GB SSD", screen_size="14 Inch", display_type="IPS", graphics="NVIDIA RTX 4060", battery="6 Cell", operating_system="Windows 11", brand="Dell", warranty="2 Years", price=72000, order_date=date(2025, 11, 12)),
            Order(customer_type="New", ram="8GB", processor="Intel i5", storage="256GB SSD", screen_size="15.6 Inch", display_type="LCD", graphics="Integrated", battery="4 Cell", operating_system="Windows 11", brand="HP", warranty="1 Year", price=45000, order_date=date(2025, 11, 10)),
            Order(customer_type="Regular", ram="32GB", processor="Intel i9", storage="1TB SSD", screen_size="17 Inch", display_type="OLED", graphics="NVIDIA RTX 4060", battery="8 Cell", operating_system="Windows 11", brand="Lenovo", warranty="3 Years", price=125000, order_date=date(2025, 11, 8)),
            Order(customer_type="New", ram="16GB", processor="Intel i7", storage="512GB SSD", screen_size="14 Inch", display_type="IPS", graphics="NVIDIA RTX 3050", battery="6 Cell", operating_system="Windows 11", brand="Asus", warranty="2 Years", price=68000, order_date=date(2025, 11, 5)),
            Order(customer_type="Regular", ram="8GB", processor="Intel i3", storage="256GB SSD", screen_size="14 Inch", display_type="LCD", graphics="Integrated", battery="4 Cell", operating_system="Linux", brand="Acer", warranty="1 Year", price=32000, order_date=date(2025, 11, 3)),
            Order(customer_type="Regular", ram="64GB", processor="Intel i9", storage="2TB SSD", screen_size="17 Inch", display_type="OLED", graphics="NVIDIA RTX 4060", battery="8 Cell", operating_system="Windows 11", brand="Dell", warranty="3 Years", price=185000, order_date=date(2025, 10, 29)),
            Order(customer_type="New", ram="16GB", processor="Intel i5", storage="512GB SSD", screen_size="15.6 Inch", display_type="IPS", graphics="Integrated", battery="6 Cell", operating_system="Windows 11", brand="HP", warranty="1 Year", price=58000, order_date=date(2025, 10, 25)),
            Order(customer_type="Regular", ram="32GB", processor="Intel i7", storage="1TB SSD", screen_size="15.6 Inch", display_type="IPS", graphics="NVIDIA RTX 3050", battery="6 Cell", operating_system="Windows 11", brand="Lenovo", warranty="2 Years", price=95000, order_date=date(2025, 10, 20)),
            Order(customer_type="New", ram="8GB", processor="Intel i3", storage="256GB SSD", screen_size="14 Inch", display_type="LCD", graphics="Integrated", battery="4 Cell", operating_system="Ubuntu", brand="Acer", warranty="1 Year", price=30000, order_date=date(2025, 10, 18)),
            Order(customer_type="Regular", ram="16GB", processor="Intel i7", storage="512GB SSD", screen_size="14 Inch", display_type="OLED", graphics="NVIDIA RTX 3050", battery="6 Cell", operating_system="Windows 11", brand="Asus", warranty="2 Years", price=65000, order_date=date(2025, 10, 15)),
        ]
        db.session.bulk_save_objects(sample_orders)
        db.session.commit()
        app.logger.info("Seeded sample orders")


if __name__ == "__main__":
    flask_app = create_app()
    port = int(os.getenv("PORT", 5000))
    flask_app.run(host="0.0.0.0", port=port, debug=flask_app.config["DEBUG"])
