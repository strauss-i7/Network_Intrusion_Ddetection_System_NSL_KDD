"""
make_sample_csv.py
------------------
Creates a small sample CSV from the real KDDTest+.arff
so the Flask API can be tested with genuine NSL-KDD records.
"""
import os
import pandas as pd
from scipy.io import arff

SCRIPT_DIR  = os.path.dirname(os.path.abspath(__file__))
ARFF_PATH   = os.path.join(SCRIPT_DIR, "..", "archive", "DataSets", "KDDTest+.arff")
OUT_PATH    = os.path.join(SCRIPT_DIR, "sample_kdd.csv")

data, meta = arff.loadarff(ARFF_PATH)
df = pd.DataFrame(data)

# Decode bytes
for col in df.columns:
    if df[col].dtype == object:
        df[col] = df[col].apply(lambda x: x.decode("utf-8") if isinstance(x, bytes) else x)

# Take 20 rows (mix of normal and anomaly), drop 'class' to simulate real upload
sample = df.sample(20, random_state=7).drop(columns=["class"], errors="ignore")
sample.to_csv(OUT_PATH, index=False)
print(f"[OK] Sample CSV saved: {OUT_PATH}")
print(sample.head(5)[["protocol_type","service","flag","src_bytes","dst_bytes"]])
