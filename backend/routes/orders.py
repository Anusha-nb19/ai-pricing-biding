from flask import Blueprint, request, jsonify
from database import db, Order
from routes.auth import token_required
from datetime import datetime

orders_bp = Blueprint("orders", __name__)


@orders_bp.route("/orders", methods=["GET"])
@token_required
def get_orders():
    """
    GET /api/orders
    Query params:
      - page (int, default 1)
      - per_page (int, default 10, max 100)
      - search (str) — matches brand, processor, ram, storage
      - brand (str) — exact filter
      - customer_type (str) — "New" or "Regular"
      - min_price (float)
      - max_price (float)
      - sort_by (str) — column name, default "order_id"
      - sort_dir (str) — "asc" or "desc", default "desc"
    """
    # Pagination
    page = max(1, request.args.get("page", 1, type=int))
    per_page = min(100, max(1, request.args.get("per_page", 10, type=int)))

    # Filters
    search = request.args.get("search", "").strip()
    brand_filter = request.args.get("brand", "").strip()
    customer_type_filter = request.args.get("customer_type", "").strip()
    min_price = request.args.get("min_price", type=float)
    max_price = request.args.get("max_price", type=float)

    # Sorting
    sort_by = request.args.get("sort_by", "order_id")
    sort_dir = request.args.get("sort_dir", "desc").lower()

    allowed_sort_cols = {
        "order_id": Order.order_id,
        "brand": Order.brand,
        "processor": Order.processor,
        "price": Order.price,
        "order_date": Order.order_date,
        "customer_type": Order.customer_type,
    }
    sort_col = allowed_sort_cols.get(sort_by, Order.order_id)
    sort_expr = sort_col.desc() if sort_dir == "desc" else sort_col.asc()

    query = Order.query

    if search:
        like = f"%{search}%"
        query = query.filter(
            db.or_(
                Order.brand.ilike(like),
                Order.processor.ilike(like),
                Order.ram.ilike(like),
                Order.storage.ilike(like),
                Order.operating_system.ilike(like),
            )
        )

    if brand_filter:
        query = query.filter(Order.brand == brand_filter)

    if customer_type_filter in ("New", "Regular"):
        query = query.filter(Order.customer_type == customer_type_filter)

    if min_price is not None:
        query = query.filter(Order.price >= min_price)

    if max_price is not None:
        query = query.filter(Order.price <= max_price)

    query = query.order_by(sort_expr)

    paginated = query.paginate(page=page, per_page=per_page, error_out=False)

    return jsonify({
        "success": True,
        "data": [o.to_dict() for o in paginated.items],
        "pagination": {
            "page": page,
            "per_page": per_page,
            "total": paginated.total,
            "pages": paginated.pages,
            "has_next": paginated.has_next,
            "has_prev": paginated.has_prev,
        },
    }), 200


@orders_bp.route("/orders/<int:order_id>", methods=["GET"])
@token_required
def get_order(order_id):
    """GET /api/orders/<id>"""
    order = Order.query.get_or_404(order_id, description=f"Order {order_id} not found")
    return jsonify({"success": True, "data": order.to_dict()}), 200


@orders_bp.route("/orders", methods=["POST"])
@token_required
def create_order():
    """POST /api/orders — create a new order."""
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"success": False, "error": "Request body must be JSON"}), 400

    required = [
        "customer_type", "ram", "processor", "storage",
        "screen_size", "display_type", "graphics",
        "battery", "operating_system", "brand", "warranty", "price",
    ]
    missing = [f for f in required if data.get(f) is None]
    if missing:
        return jsonify({"success": False, "error": f"Missing fields: {', '.join(missing)}"}), 400

    try:
        order = Order(
            customer_type=data["customer_type"],
            ram=data["ram"],
            processor=data["processor"],
            storage=data["storage"],
            screen_size=data["screen_size"],
            display_type=data["display_type"],
            graphics=data["graphics"],
            battery=data["battery"],
            operating_system=data["operating_system"],
            brand=data["brand"],
            warranty=data["warranty"],
            price=float(data["price"]),
            order_date=datetime.utcnow().date(),
        )
        db.session.add(order)
        db.session.commit()
        return jsonify({"success": True, "data": order.to_dict()}), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"success": False, "error": str(e)}), 500


@orders_bp.route("/orders/<int:order_id>", methods=["DELETE"])
@token_required
def delete_order(order_id):
    """DELETE /api/orders/<id>"""
    order = Order.query.get_or_404(order_id, description=f"Order {order_id} not found")
    try:
        db.session.delete(order)
        db.session.commit()
        return jsonify({"success": True, "message": f"Order {order_id} deleted"}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"success": False, "error": str(e)}), 500


@orders_bp.route("/orders/stats", methods=["GET"])
@token_required
def order_stats():
    """GET /api/orders/stats — summary statistics."""
    from sqlalchemy import func

    total = Order.query.count()
    avg_price = db.session.query(func.avg(Order.price)).scalar() or 0
    max_price = db.session.query(func.max(Order.price)).scalar() or 0
    min_price_val = db.session.query(func.min(Order.price)).scalar() or 0

    brand_stats = (
        db.session.query(Order.brand, func.count(Order.order_id).label("count"),
                         func.avg(Order.price).label("avg_price"))
        .group_by(Order.brand)
        .all()
    )

    return jsonify({
        "success": True,
        "data": {
            "total_orders": total,
            "average_price": round(float(avg_price), 2),
            "max_price": float(max_price),
            "min_price": float(min_price_val),
            "by_brand": [
                {"brand": b, "count": c, "avg_price": round(float(a), 2)}
                for b, c, a in brand_stats
            ],
        },
    }), 200
