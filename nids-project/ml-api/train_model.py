"""
train_model.py  --  NIDS Model Training (NSL-KDD Dataset)
----------------------------------------------------------
Loads KDDTrain+.arff and KDDTest+.arff, applies the exact preprocessing
from System.ipynb, trains the Random Forest classifier, and saves:
  - model/rf_model.pkl        (trained RandomForestClassifier)
  - model/label_encoders.pkl  (dict of LabelEncoders for categorical cols)

Run once before starting the Flask API:
    python train_model.py
"""

import os
import sys
import joblib
import numpy  as np
import pandas as pd
from scipy.io import arff
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

# ── Paths ─────────────────────────────────────────────────────────────────────
SCRIPT_DIR   = os.path.dirname(os.path.abspath(__file__))
ARCHIVE_DIR  = os.path.join(SCRIPT_DIR, "..", "archive", "DataSets")
TRAIN_ARFF   = os.path.join(ARCHIVE_DIR, "KDDTrain+.arff")
TEST_ARFF    = os.path.join(ARCHIVE_DIR, "KDDTest+.arff")
MODEL_DIR    = os.path.join(SCRIPT_DIR, "model")
MODEL_PATH   = os.path.join(MODEL_DIR, "rf_model.pkl")
ENCODER_PATH = os.path.join(MODEL_DIR, "label_encoders.pkl")

CATEGORICAL_COLS = ["protocol_type", "service", "flag"]
TARGET_COL       = "class"

# ── Load ARFF data ────────────────────────────────────────────────────────────
print("[*] Loading KDDTrain+.arff ...")
train_data, _ = arff.loadarff(TRAIN_ARFF)
train_df = pd.DataFrame(train_data)

print("[*] Loading KDDTest+.arff ...")
test_data, _ = arff.loadarff(TEST_ARFF)
test_df = pd.DataFrame(test_data)

print(f"    Train shape: {train_df.shape}")
print(f"    Test  shape: {test_df.shape}")

# ── Decode byte strings (ARFF loads strings as bytes) ────────────────────────
print("[*] Decoding byte strings ...")
for col in train_df.columns:
    if train_df[col].dtype == object:
        train_df[col] = train_df[col].apply(
            lambda x: x.decode("utf-8") if isinstance(x, bytes) else x
        )
for col in test_df.columns:
    if test_df[col].dtype == object:
        test_df[col] = test_df[col].apply(
            lambda x: x.decode("utf-8") if isinstance(x, bytes) else x
        )

# ── Label-encode categorical columns (fit on combined train+test) ─────────────
print("[*] Label-encoding categorical columns ...")
encoders = {}
for col in CATEGORICAL_COLS:
    le = LabelEncoder()
    combined = pd.concat([train_df[col], test_df[col]])
    le.fit(combined)
    train_df[col] = le.transform(train_df[col])
    test_df[col]  = le.transform(test_df[col])
    encoders[col] = le
    print(f"    {col}: {list(le.classes_)}")

# ── Encode target variable  (normal -> 0, everything else -> 1) ──────────────
print("[*] Encoding target variable ...")
train_df[TARGET_COL] = train_df[TARGET_COL].apply(
    lambda x: 0 if str(x).lower() == "normal" else 1
)
test_df[TARGET_COL] = test_df[TARGET_COL].apply(
    lambda x: 0 if str(x).lower() == "normal" else 1
)

# ── Feature / target split ────────────────────────────────────────────────────
# Drop any extra columns like 'difficulty' if present
drop_cols = [c for c in [TARGET_COL, "difficulty", "difficulty_level"] if c in train_df.columns]

X_train = train_df.drop(columns=drop_cols)
y_train = train_df[TARGET_COL]

X_test  = test_df.drop(columns=drop_cols)
y_test  = test_df[TARGET_COL]

print(f"\n    Features used: {X_train.shape[1]}")
print(f"    Train class balance:\n{y_train.value_counts().to_string()}")

# ── Train Random Forest (same params as System.ipynb) ────────────────────────
print("\n[*] Training RandomForestClassifier ...")
rf_model = RandomForestClassifier(
    n_estimators=200,
    max_depth=20,
    min_samples_split=5,
    random_state=42,
    n_jobs=-1,
)
rf_model.fit(X_train, y_train)

# ── Evaluate on official KDD test set ────────────────────────────────────────
y_pred = rf_model.predict(X_test)
acc    = accuracy_score(y_test, y_pred)

print(f"\n[OK] Test Accuracy: {acc:.4f} ({acc*100:.2f}%)")
print("\n[OK] Classification Report:")
print(classification_report(y_test, y_pred, target_names=["Normal", "Anomaly"]))
print("[OK] Confusion Matrix:")
print(confusion_matrix(y_test, y_pred))

# Store feature columns so Flask API can align user CSVs
feature_columns = list(X_train.columns)

# ── Save model + encoders ─────────────────────────────────────────────────────
os.makedirs(MODEL_DIR, exist_ok=True)

joblib.dump(rf_model, MODEL_PATH)
print(f"\n[OK] Saved {MODEL_PATH}")

joblib.dump({"encoders": encoders, "feature_columns": feature_columns}, ENCODER_PATH)
print(f"[OK] Saved {ENCODER_PATH}")

print("\n[DONE] Training complete. Start the Flask API: python app.py")
