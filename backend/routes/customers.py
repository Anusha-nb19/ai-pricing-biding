from flask import Blueprint, request, jsonify
from database import db, Customer
from routes.auth import token_required

customers_bp = Blueprint("customers", __name__)


@customers_bp.route("/customers", methods=["GET"])
@token_required
def get_customers():
    """
    GET /api/customers
    Query params: page, per_page, search, customer_type, sort_by, sort_dir
    """
    page = max(1, request.args.get("page", 1, type=int))
    per_page = min(100, max(1, request.args.get("per_page", 10, type=int)))
    search = request.args.get("search", "").strip()
    customer_type_filter = request.args.get("customer_type", "").strip()
    sort_by = request.args.get("sort_by", "customer_id")
    sort_dir = request.args.get("sort_dir", "asc").lower()

    allowed_sort = {
        "customer_id": Customer.customer_id,
        "customer_name": Customer.customer_name,
        "total_orders": Customer.total_orders,
        "discount_percentage": Customer.discount_percentage,
    }
    sort_col = allowed_sort.get(sort_by, Customer.customer_id)
    sort_expr = sort_col.desc() if sort_dir == "desc" else sort_col.asc()

    query = Customer.query

    if search:
        like = f"%{search}%"
        query = query.filter(Customer.customer_name.ilike(like))

    if customer_type_filter in ("New", "Regular"):
        query = query.filter(Customer.customer_type == customer_type_filter)

    query = query.order_by(sort_expr)
    paginated = query.paginate(page=page, per_page=per_page, error_out=False)

    return jsonify({
        "success": True,
        "data": [c.to_dict() for c in paginated.items],
        "pagination": {
            "page": page,
            "per_page": per_page,
            "total": paginated.total,
            "pages": paginated.pages,
            "has_next": paginated.has_next,
            "has_prev": paginated.has_prev,
        },
    }), 200


@customers_bp.route("/customers/<int:customer_id>", methods=["GET"])
@token_required
def get_customer(customer_id):
    """GET /api/customers/<id>"""
    customer = Customer.query.get_or_404(customer_id)
    return jsonify({"success": True, "data": customer.to_dict()}), 200


@customers_bp.route("/customers", methods=["POST"])
@token_required
def create_customer():
    """POST /api/customers"""
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"success": False, "error": "Request body must be JSON"}), 400

    customer_name = (data.get("customer_name") or "").strip()
    if not customer_name:
        return jsonify({"success": False, "error": "customer_name is required"}), 400

    customer_type = data.get("customer_type", "New")
    if customer_type not in ("New", "Regular"):
        return jsonify({"success": False, "error": "customer_type must be 'New' or 'Regular'"}), 422

    try:
        customer = Customer(
            customer_name=customer_name,
            customer_type=customer_type,
            total_orders=int(data.get("total_orders", 0)),
            discount_percentage=float(data.get("discount_percentage", 0.0)),
        )
        db.session.add(customer)
        db.session.commit()
        return jsonify({"success": True, "data": customer.to_dict()}), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"success": False, "error": str(e)}), 500


@customers_bp.route("/customers/<int:customer_id>", methods=["PUT"])
@token_required
def update_customer(customer_id):
    """PUT /api/customers/<id>"""
    customer = Customer.query.get_or_404(customer_id)
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"success": False, "error": "Request body must be JSON"}), 400

    try:
        if "customer_name" in data and data["customer_name"].strip():
            customer.customer_name = data["customer_name"].strip()
        if "customer_type" in data:
            if data["customer_type"] not in ("New", "Regular"):
                return jsonify({"success": False, "error": "customer_type must be 'New' or 'Regular'"}), 422
            customer.customer_type = data["customer_type"]
        if "total_orders" in data:
            customer.total_orders = int(data["total_orders"])
        if "discount_percentage" in data:
            customer.discount_percentage = float(data["discount_percentage"])

        db.session.commit()
        return jsonify({"success": True, "data": customer.to_dict()}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"success": False, "error": str(e)}), 500


@customers_bp.route("/customers/<int:customer_id>", methods=["DELETE"])
@token_required
def delete_customer(customer_id):
    """DELETE /api/customers/<id>"""
    customer = Customer.query.get_or_404(customer_id)
    try:
        db.session.delete(customer)
        db.session.commit()
        return jsonify({"success": True, "message": f"Customer {customer_id} deleted"}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"success": False, "error": str(e)}), 500
