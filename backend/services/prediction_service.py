import os
import joblib
import numpy as np
import pandas as pd
from flask import current_app

# ── Label encoding maps (must match train_model.py) ─────────────────────────
CUSTOMER_TYPE_MAP = {"New": 0, "Regular": 1}
RAM_MAP = {"8GB": 0, "16GB": 1, "32GB": 2, "64GB": 3}
PROCESSOR_MAP = {"Intel i3": 0, "Intel i5": 1, "Intel i7": 2, "Intel i9": 3}
STORAGE_MAP = {"256GB SSD": 0, "512GB SSD": 1, "1TB SSD": 2, "2TB SSD": 3}
SCREEN_SIZE_MAP = {"14 Inch": 0, "15.6 Inch": 1, "17 Inch": 2}
DISPLAY_TYPE_MAP = {"LCD": 0, "IPS": 1, "OLED": 2}
GRAPHICS_MAP = {
    "Integrated": 0,
    "NVIDIA RTX 3050": 1,
    "RTX 3050": 1,
    "NVIDIA RTX 4060": 2,
    "RTX 4060": 2,
}
BATTERY_MAP = {"4 Cell": 0, "6 Cell": 1, "8 Cell": 2}
OS_MAP = {"Windows 11": 0, "Linux": 1, "Ubuntu": 2}
BRAND_MAP = {"Acer": 0, "Asus": 1, "Dell": 2, "HP": 3, "Lenovo": 4}
WARRANTY_MAP = {"1 Year": 0, "2 Years": 1, "3 Years": 2}

# Feature column order — must match training order
FEATURE_COLUMNS = [
    "customer_type", "ram", "processor", "storage",
    "screen_size", "display_type", "graphics",
    "battery", "operating_system", "brand", "warranty",
]

_model = None


def _load_model():
    """Lazy-load and cache the trained ML model."""
    global _model
    if _model is None:
        model_path = current_app.config["MODEL_PATH"]
        if not os.path.exists(model_path):
            raise FileNotFoundError(
                f"Model file not found at {model_path}. "
                "Run train_model.py first."
            )
        _model = joblib.load(model_path)
    return _model


def _encode_feature(value: str, mapping: dict, field_name: str) -> int:
    """Encode a string feature using its label map, raising on unknown values."""
    if value not in mapping:
        known = list(mapping.keys())
        raise ValueError(
            f"Unknown value '{value}' for field '{field_name}'. "
            f"Accepted values: {known}"
        )
    return mapping[value]


def predict_price(payload: dict) -> dict:
    """
    Predict laptop price from a configuration payload.

    Args:
        payload: dict with keys matching the API request schema.

    Returns:
        dict with recommended_price, minimum_price, maximum_price, confidence_score.
    """
    # ── Validate & encode features ────────────────────────────────────────────
    customer_type = payload.get("customer_type", "New")
    ram = payload.get("ram", "8GB")
    processor = payload.get("processor", "Intel i5")
    storage = payload.get("storage", "256GB SSD")
    screen_size = payload.get("screen_size", "14 Inch")
    display_type = payload.get("display_type", "LCD")
    graphics = payload.get("graphics", "Integrated")
    battery = payload.get("battery", "4 Cell")
    operating_system = payload.get("operating_system", "Windows 11")
    brand = payload.get("brand", "HP")
    warranty = payload.get("warranty", "1 Year")

    features = [
        _encode_feature(customer_type, CUSTOMER_TYPE_MAP, "customer_type"),
        _encode_feature(ram, RAM_MAP, "ram"),
        _encode_feature(processor, PROCESSOR_MAP, "processor"),
        _encode_feature(storage, STORAGE_MAP, "storage"),
        _encode_feature(screen_size, SCREEN_SIZE_MAP, "screen_size"),
        _encode_feature(display_type, DISPLAY_TYPE_MAP, "display_type"),
        _encode_feature(graphics, GRAPHICS_MAP, "graphics"),
        _encode_feature(battery, BATTERY_MAP, "battery"),
        _encode_feature(operating_system, OS_MAP, "operating_system"),
        _encode_feature(brand, BRAND_MAP, "brand"),
        _encode_feature(warranty, WARRANTY_MAP, "warranty"),
    ]

    df = pd.DataFrame([features], columns=FEATURE_COLUMNS)

    # ── Load model & predict ──────────────────────────────────────────────────
    model = _load_model()
    predicted_price = float(model.predict(df)[0])
    predicted_price = max(predicted_price, 10000)  # floor

    # ── Confidence score from tree variance ──────────────────────────────────
    try:
        tree_predictions = np.array([
            tree.predict(df)[0] for tree in model.estimators_
        ])
        std_dev = float(np.std(tree_predictions))
        # Higher variance → lower confidence
        coeff_of_variation = std_dev / max(predicted_price, 1)
        confidence_score = max(60, min(99, round(100 - coeff_of_variation * 100)))
    except Exception:
        confidence_score = 85  # fallback

    recommended_price = round(predicted_price, -2)   # round to nearest 100
    minimum_price = round(predicted_price * 0.93, -2)
    maximum_price = round(predicted_price * 1.08, -2)

    return {
        "recommended_price": int(recommended_price),
        "minimum_price": int(minimum_price),
        "maximum_price": int(maximum_price),
        "confidence_score": confidence_score,
    }
