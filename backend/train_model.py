"""
train_model.py — Train the Random Forest Regressor for laptop price prediction.

Usage:
    python train_model.py                     # uses orders.csv in current directory
    python train_model.py --csv my_data.csv  # custom CSV path
    python train_model.py --generate          # generate synthetic data and train

The trained model is saved to model/pricing_model.pkl.
"""
import os
import sys
import argparse
import numpy as np
import pandas as pd
import joblib
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import mean_absolute_error, r2_score

# ── Label maps (must match prediction_service.py) ─────────────────────────────
LABEL_COLS = [
    "customer_type", "ram", "processor", "storage",
    "screen_size", "display_type", "graphics",
    "battery", "operating_system", "brand", "warranty",
]

FEATURE_COLUMNS = LABEL_COLS  # no numeric features beyond encoded categoricals
TARGET_COLUMN = "price"

MODEL_PATH = os.path.join(os.path.dirname(__file__), "model", "pricing_model.pkl")


# ── Synthetic data generator ───────────────────────────────────────────────────
def generate_synthetic_data(n_samples: int = 1500) -> pd.DataFrame:
    """Generate realistic synthetic laptop order data for training."""
    rng = np.random.default_rng(42)

    customer_types = rng.choice(["New", "Regular"], n_samples, p=[0.35, 0.65])
    rams = rng.choice(["8GB", "16GB", "32GB", "64GB"], n_samples, p=[0.30, 0.40, 0.20, 0.10])
    processors = rng.choice(["Intel i3", "Intel i5", "Intel i7", "Intel i9"], n_samples, p=[0.20, 0.35, 0.30, 0.15])
    storages = rng.choice(["256GB SSD", "512GB SSD", "1TB SSD", "2TB SSD"], n_samples, p=[0.25, 0.40, 0.25, 0.10])
    screen_sizes = rng.choice(["14 Inch", "15.6 Inch", "17 Inch"], n_samples, p=[0.40, 0.45, 0.15])
    display_types = rng.choice(["LCD", "IPS", "OLED"], n_samples, p=[0.30, 0.50, 0.20])
    graphics_options = rng.choice(["Integrated", "NVIDIA RTX 3050", "NVIDIA RTX 4060"], n_samples, p=[0.45, 0.35, 0.20])
    batteries = rng.choice(["4 Cell", "6 Cell", "8 Cell"], n_samples, p=[0.30, 0.50, 0.20])
    os_options = rng.choice(["Windows 11", "Linux", "Ubuntu"], n_samples, p=[0.70, 0.20, 0.10])
    brands = rng.choice(["Dell", "HP", "Lenovo", "Asus", "Acer"], n_samples, p=[0.25, 0.20, 0.20, 0.20, 0.15])
    warranties = rng.choice(["1 Year", "2 Years", "3 Years"], n_samples, p=[0.40, 0.40, 0.20])

    # Price model: additive components + noise
    base_price = np.full(n_samples, 28000.0)

    ram_add = {"8GB": 0, "16GB": 10000, "32GB": 24000, "64GB": 44000}
    cpu_add = {"Intel i3": 0, "Intel i5": 7000, "Intel i7": 17000, "Intel i9": 29000}
    storage_add = {"256GB SSD": 0, "512GB SSD": 5500, "1TB SSD": 13000, "2TB SSD": 24000}
    gpu_add = {"Integrated": 0, "NVIDIA RTX 3050": 13000, "NVIDIA RTX 4060": 26000}
    display_add = {"LCD": 0, "IPS": 2000, "OLED": 6000}
    size_add = {"14 Inch": 0, "15.6 Inch": 1500, "17 Inch": 3000}
    battery_add = {"4 Cell": 0, "6 Cell": 1000, "8 Cell": 2500}
    warranty_add = {"1 Year": 0, "2 Years": 1500, "3 Years": 3000}
    brand_add = {"Acer": -2000, "HP": 0, "Asus": 2000, "Lenovo": 3000, "Dell": 4000}

    for i in range(n_samples):
        base_price[i] += (
            ram_add[rams[i]]
            + cpu_add[processors[i]]
            + storage_add[storages[i]]
            + gpu_add[graphics_options[i]]
            + display_add[display_types[i]]
            + size_add[screen_sizes[i]]
            + battery_add[batteries[i]]
            + warranty_add[warranties[i]]
            + brand_add[brands[i]]
        )
        if customer_types[i] == "Regular":
            base_price[i] *= 0.93

    # Add Gaussian noise (±5 %)
    noise = rng.normal(0, base_price * 0.05)
    prices = np.clip(base_price + noise, 15000, 300000).round(-2)

    return pd.DataFrame({
        "customer_type": customer_types,
        "ram": rams,
        "processor": processors,
        "storage": storages,
        "screen_size": screen_sizes,
        "display_type": display_types,
        "graphics": graphics_options,
        "battery": batteries,
        "operating_system": os_options,
        "brand": brands,
        "warranty": warranties,
        "price": prices,
    })


# ── Training ───────────────────────────────────────────────────────────────────
def train(df: pd.DataFrame) -> None:
    print(f"\n📊 Dataset shape: {df.shape}")
    print(f"   Columns: {list(df.columns)}")
    print(f"   Price range: ₹{df['price'].min():,.0f} – ₹{df['price'].max():,.0f}")
    print(f"   Average price: ₹{df['price'].mean():,.0f}\n")

    # Encode categoricals
    encoders = {}
    df_enc = df.copy()
    for col in LABEL_COLS:
        le = LabelEncoder()
        df_enc[col] = le.fit_transform(df_enc[col].astype(str))
        encoders[col] = le

    X = df_enc[FEATURE_COLUMNS]
    y = df_enc[TARGET_COLUMN]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    print("🌲 Training Random Forest Regressor …")
    model = RandomForestRegressor(
        n_estimators=200,
        max_depth=None,
        min_samples_split=2,
        min_samples_leaf=1,
        max_features="sqrt",
        random_state=42,
        n_jobs=-1,
    )
    model.fit(X_train, y_train)

    # Evaluate
    y_pred = model.predict(X_test)
    mae = mean_absolute_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)
    print(f"\n✅ Training complete!")
    print(f"   MAE  : ₹{mae:,.0f}")
    print(f"   R²   : {r2:.4f}")

    # Feature importance
    importances = sorted(
        zip(FEATURE_COLUMNS, model.feature_importances_),
        key=lambda x: x[1], reverse=True,
    )
    print("\n📈 Feature importances:")
    for feat, imp in importances:
        bar = "█" * int(imp * 40)
        print(f"   {feat:<20} {bar} {imp:.3f}")

    # Save
    os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)
    joblib.dump(model, MODEL_PATH)
    print(f"\n💾 Model saved → {MODEL_PATH}\n")


# ── CLI ────────────────────────────────────────────────────────────────────────
def main():
    parser = argparse.ArgumentParser(description="Train the AI pricing model")
    parser.add_argument("--csv", default="orders.csv", help="Path to orders CSV")
    parser.add_argument("--generate", action="store_true",
                        help="Generate synthetic data instead of loading CSV")
    parser.add_argument("--samples", type=int, default=1500,
                        help="Number of synthetic samples (default 1500)")
    args = parser.parse_args()

    if args.generate:
        print(f"🔧 Generating {args.samples} synthetic training samples …")
        df = generate_synthetic_data(args.samples)
        df.to_csv("orders.csv", index=False)
        print("   Saved as orders.csv")
    else:
        if not os.path.exists(args.csv):
            print(f"❌  CSV not found at '{args.csv}'.")
            print("    Run with --generate to create synthetic data:")
            print("    python train_model.py --generate")
            sys.exit(1)

        print(f"📂 Loading data from {args.csv} …")
        df = pd.read_csv(args.csv)

        required_cols = FEATURE_COLUMNS + [TARGET_COLUMN]
        missing = [c for c in required_cols if c not in df.columns]
        if missing:
            print(f"❌  Missing columns in CSV: {missing}")
            sys.exit(1)

    train(df)


if __name__ == "__main__":
    main()
