from flask import Blueprint, request, jsonify
from routes.auth import token_required
from services.prediction_service import predict_price

pricing_bp = Blueprint("pricing", __name__)


@pricing_bp.route("/predict", methods=["POST"])
@token_required
def predict():
    """
    POST /api/predict
    Returns AI-predicted pricing for a given laptop configuration.
    """
    payload = request.get_json(silent=True)
    if not payload:
        return jsonify({"success": False, "error": "Request body must be JSON"}), 400

    required_fields = [
        "customer_type", "ram", "processor", "storage",
        "screen_size", "display_type", "graphics",
        "battery", "operating_system", "brand", "warranty",
    ]
    missing = [f for f in required_fields if not payload.get(f)]
    if missing:
        return jsonify({
            "success": False,
            "error": f"Missing required fields: {', '.join(missing)}",
        }), 400

    try:
        result = predict_price(payload)
        return jsonify({"success": True, **result}), 200
    except FileNotFoundError as e:
        return jsonify({"success": False, "error": str(e)}), 503
    except ValueError as e:
        return jsonify({"success": False, "error": str(e)}), 422
    except Exception as e:
        return jsonify({"success": False, "error": f"Prediction failed: {str(e)}"}), 500
