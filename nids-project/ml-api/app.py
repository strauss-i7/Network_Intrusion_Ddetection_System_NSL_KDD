"""
app.py  --  NIDS Flask ML API (NSL-KDD Real Model)
---------------------------------------------------
Endpoints:
  GET  /health   -- liveness check
  POST /predict  -- accepts a CSV file, preprocesses it the same way as
                    System.ipynb (decode bytes, label-encode categoricals,
                    drop label cols), then predicts with the real Random Forest
                    trained on KDDTrain+ / KDDTest+.
"""

import os
import io
import sys
import traceback

import joblib
import numpy  as np
import pandas as pd
from dotenv     import load_dotenv
from flask      import Flask, request, jsonify
from flask_cors import CORS

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

load_dotenv()

app  = Flask(__name__)
CORS(app)

# ── Paths ─────────────────────────────────────────────────────────────────────
SCRIPT_DIR   = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH   = os.path.join(SCRIPT_DIR, "model", "rf_model.pkl")
ENCODER_PATH = os.path.join(SCRIPT_DIR, "model", "label_encoders.pkl")

CATEGORICAL_COLS = ["protocol_type", "service", "flag"]
TARGET_COLS      = {"class", "difficulty", "difficulty_level"}   # to drop from user CSV

# ── Load model artefacts ──────────────────────────────────────────────────────
try:
    rf_model         = joblib.load(MODEL_PATH)
    encoder_bundle   = joblib.load(ENCODER_PATH)
    label_encoders   = encoder_bundle["encoders"]          # dict of LabelEncoders
    feature_columns  = encoder_bundle["feature_columns"]   # ordered list of 41 cols
    print(f"[OK] Model  loaded from {MODEL_PATH}")
    print(f"[OK] Encoders loaded. Features: {len(feature_columns)}")
except FileNotFoundError as exc:
    print(f"[ERR] {exc}")
    print("[!] Run  python train_model.py  first to generate model artefacts.")
    rf_model        = None
    label_encoders  = None
    feature_columns = None


# ── /health ───────────────────────────────────────────────────────────────────
@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status":  "ok" if rf_model else "model_not_loaded",
        "model":   "RandomForest (NSL-KDD)",
        "features": len(feature_columns) if feature_columns else 0,
    })


# ── preprocessing helper ──────────────────────────────────────────────────────
def preprocess(df: pd.DataFrame) -> pd.DataFrame:
    """
    Apply the same preprocessing as System.ipynb:
      1. Decode byte strings (ARFF legacy)
      2. Drop target / difficulty columns if present
      3. Label-encode protocol_type, service, flag
      4. Align to the 41 trained feature columns (pad / drop extras)
      5. Fill any remaining NaN with 0
      6. Cast all columns to float32
    """
    df = df.copy()

    # 1. Decode bytes
    for col in df.columns:
        if df[col].dtype == object:
            df[col] = df[col].apply(
                lambda x: x.decode("utf-8") if isinstance(x, bytes) else x
            )

    # 2. Drop label / difficulty columns
    drop = [c for c in df.columns if c.lower() in TARGET_COLS]
    df.drop(columns=drop, inplace=True, errors="ignore")

    # 3. Label-encode categorical columns
    for col in CATEGORICAL_COLS:
        if col not in df.columns:
            continue
        le = label_encoders.get(col)
        if le is None:
            df[col] = 0
            continue
        known = set(le.classes_)
        # Map unknown values to the first known class (graceful fallback)
        df[col] = df[col].astype(str).apply(
            lambda v: v if v in known else le.classes_[0]
        )
        df[col] = le.transform(df[col])

    # 4. Align columns to what the model was trained on
    for col in feature_columns:
        if col not in df.columns:
            df[col] = 0          # pad missing feature with 0
    df = df[feature_columns]     # reorder / drop extras

    # 5 & 6. Fill NaN and cast
    df = df.fillna(0).astype(np.float32)
    return df


# ── /predict ──────────────────────────────────────────────────────────────────
@app.route("/predict", methods=["POST"])
def predict():
    if rf_model is None:
        return jsonify({"error": "Model not loaded. Run python train_model.py first."}), 503

    if "file" not in request.files:
        return jsonify({"error": "No file uploaded. Send a CSV as multipart/form-data field 'file'."}), 400

    file = request.files["file"]
    if not file.filename.lower().endswith(".csv"):
        return jsonify({"error": "Only CSV files are supported."}), 400

    try:
        content = file.read().decode("utf-8", errors="replace")
        df_raw  = pd.read_csv(io.StringIO(content))

        if df_raw.empty:
            return jsonify({"error": "The uploaded CSV is empty."}), 400

        df_proc = preprocess(df_raw)

        proba   = rf_model.predict_proba(df_proc)   # shape: (n, 2)
        preds   = rf_model.predict(df_proc)          # 0 = Normal, 1 = Anomaly

        predictions = []
        for i, (pred, prob) in enumerate(zip(preds, proba)):
            label      = "Normal" if pred == 0 else "Anomaly"
            confidence = round(float(max(prob)) * 100, 1)
            predictions.append({
                "row":        i + 1,
                "label":      label,
                "confidence": confidence,
            })

        total    = len(predictions)
        normal   = int(sum(1 for p in predictions if p["label"] == "Normal"))
        anomalies = total - normal
        attack_pct = round(anomalies / total * 100, 2) if total else 0.0

        return jsonify({
            "total_records": total,
            "normal":        normal,
            "anomalies":     anomalies,
            "attack_percent": attack_pct,
            "predictions":   predictions,
        })

    except Exception:
        traceback.print_exc()
        return jsonify({"error": "An error occurred while processing the file."}), 500


# ── run ───────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    port  = int(os.getenv("FLASK_PORT", 8000))
    debug = os.getenv("FLASK_DEBUG", "false").lower() == "true"
    print(f"[OK] NIDS Flask API running on http://0.0.0.0:{port}")
    app.run(host="0.0.0.0", port=port, debug=debug)
