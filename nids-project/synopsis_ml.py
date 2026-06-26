"""
synopsis_ml.py
--------------
Generates a clean 3-page ML-focused synopsis PDF for the NIDS project.
Covers: Dataset, Data Processing, Model Training + Results + Flowchart.
Run: python synopsis_ml.py
"""

from fpdf import FPDF
from fpdf.enums import XPos, YPos
from datetime import date
import os

OUT = "NIDS_ML_Synopsis.pdf"

# ── Colour palette ─────────────────────────────────────────────────────────────
C_DARK   = (15,  30,  70)
C_MID    = (30,  90, 180)
C_LIGHT  = (215, 230, 250)
C_ACCENT = (0,  160,  90)
C_WHITE  = (255, 255, 255)
C_BLACK  = (20,  20,  20)
C_GREY   = (100, 100, 100)
C_LGREY  = (245, 245, 248)
C_BORDER = (190, 205, 230)
C_ORANGE = (220, 110,  20)


class PDF(FPDF):
    def header(self):
        if self.page_no() == 1:
            return
        self.set_fill_color(*C_DARK)
        self.rect(0, 0, 210, 9, "F")
        self.set_y(11)
        self.set_font("Helvetica", "I", 7)
        self.set_text_color(*C_LIGHT)
        self.cell(0, 0, "NIDS Using Machine Learning  |  ML & Data Processing Synopsis", align="C")
        self.set_text_color(*C_BLACK)
        self.ln(5)

    def footer(self):
        self.set_y(-13)
        self.set_draw_color(*C_MID)
        self.set_line_width(0.3)
        self.line(20, self.get_y(), 190, self.get_y())
        self.ln(1)
        self.set_font("Helvetica", "I", 7.5)
        self.set_text_color(*C_GREY)
        self.cell(0, 5,
                  f"Page {self.page_no()}  |  {date.today().strftime('%B %Y')}",
                  align="C")
        self.set_text_color(*C_BLACK)

    # ── helpers ───────────────────────────────────────────────────────────────
    def sec(self, title):
        self.ln(4)
        self.set_fill_color(*C_MID)
        self.rect(20, self.get_y(), 4, 7, "F")
        self.set_x(26)
        self.set_font("Helvetica", "B", 12)
        self.set_text_color(*C_DARK)
        self.cell(0, 7, title, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        y = self.get_y()
        self.set_draw_color(*C_MID)
        self.set_line_width(0.4)
        self.line(20, y, 190, y)
        self.set_text_color(*C_BLACK)
        self.ln(2)

    def body(self, txt):
        self.set_font("Helvetica", "", 10)
        self.set_text_color(*C_BLACK)
        self.set_x(20)
        self.multi_cell(170, 5.5, txt)
        self.ln(1)

    def kv(self, rows, c1=52):
        c2 = 170 - c1
        for i, (k, v) in enumerate(rows):
            bg = C_LGREY if i % 2 == 0 else C_WHITE
            self.set_fill_color(*bg)
            self.set_draw_color(*C_BORDER)
            self.set_line_width(0.2)
            self.set_font("Helvetica", "B", 9.5)
            self.set_text_color(*C_DARK)
            self.cell(c1, 7, f"  {k}", border=1, fill=True)
            self.set_font("Helvetica", "", 9.5)
            self.set_text_color(*C_BLACK)
            self.cell(c2, 7, f"  {v}", border=1, fill=(i % 2 == 0),
                      new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    def callout(self, txt, bg=None, fg=None):
        bg = bg or C_LIGHT
        fg = fg or C_DARK
        self.set_fill_color(*bg)
        self.set_draw_color(*C_MID)
        self.set_text_color(*fg)
        self.set_font("Helvetica", "I", 9.5)
        self.set_x(20)
        self.multi_cell(170, 6, f"  {txt}", border=1, fill=True)
        self.set_text_color(*C_BLACK)
        self.ln(2)

    # ── flowchart helpers ─────────────────────────────────────────────────────
    def flow_box(self, x, y, w, h, label, sub="",
                 fill=C_MID, text=C_WHITE, radius=2):
        """Draw a rounded-ish box (just a filled rect with border)."""
        self.set_fill_color(*fill)
        self.set_draw_color(*C_DARK)
        self.set_line_width(0.4)
        self.rect(x, y, w, h, "FD")
        # label
        self.set_font("Helvetica", "B", 9)
        self.set_text_color(*text)
        self.set_xy(x, y + (h - 5) / 2 - (2.5 if sub else 0))
        self.cell(w, 5, label, align="C")
        if sub:
            self.set_font("Helvetica", "", 7.5)
            self.set_text_color(*(200, 230, 255) if fill == C_MID else C_GREY)
            self.set_xy(x, y + (h - 5) / 2 + 3)
            self.cell(w, 4, sub, align="C")
        self.set_text_color(*C_BLACK)

    def arrow(self, x1, y1, x2, y2):
        """Draw a downward arrow line with arrowhead."""
        self.set_draw_color(*C_DARK)
        self.set_line_width(0.5)
        self.line(x1, y1, x2, y2 - 1.5)
        # arrowhead (triangle approximation via 3 lines)
        self.line(x2 - 2, y2 - 3, x2, y2)
        self.line(x2 + 2, y2 - 3, x2, y2)


# ══════════════════════════════════════════════════════════════════════════════
def build():
    pdf = PDF()
    pdf.set_auto_page_break(auto=True, margin=18)
    pdf.set_margins(20, 20, 20)

    # ═════════════════════════════════════════════════════════════════════════
    # PAGE 1  --  COVER + DATASET
    # ═════════════════════════════════════════════════════════════════════════
    pdf.add_page()

    # Header band
    pdf.set_fill_color(*C_DARK)
    pdf.rect(0, 0, 210, 55, "F")
    pdf.set_fill_color(*C_MID)
    pdf.rect(0, 52, 210, 5, "F")

    pdf.set_xy(0, 10)
    pdf.set_font("Helvetica", "B", 19)
    pdf.set_text_color(*C_WHITE)
    pdf.cell(210, 9, "Network Intrusion Detection System", align="C",
             new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_font("Helvetica", "", 11)
    pdf.set_text_color(160, 205, 255)
    pdf.cell(210, 7, "ML Model Training & Data Processing Synopsis", align="C",
             new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(2)
    pdf.set_font("Helvetica", "B", 8.5)
    pdf.set_text_color(100, 160, 230)
    pdf.cell(210, 5, "NSL-KDD Dataset  |  Random Forest Classifier  |  Scikit-learn",
             align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    pdf.set_text_color(*C_BLACK)
    pdf.set_y(63)

    # quick stats row
    stats = [
        ("Training Records",  "125,973"),
        ("Test Records",       "22,544"),
        ("Features",              "41"),
        ("Model Accuracy",      "77.24%"),
    ]
    bw = 170 // 4
    sy = pdf.get_y()
    for label, val in stats:
        sx = pdf.get_x()
        pdf.set_fill_color(*C_DARK)
        pdf.rect(sx, sy, bw - 2, 20, "F")
        pdf.set_xy(sx, sy + 2)
        pdf.set_font("Helvetica", "B", 14)
        pdf.set_text_color(*C_WHITE)
        pdf.cell(bw - 2, 7, val, align="C")
        pdf.set_xy(sx, sy + 10)
        pdf.set_font("Helvetica", "", 7)
        pdf.set_text_color(170, 205, 255)
        pdf.cell(bw - 2, 5, label, align="C")
        pdf.set_xy(sx + bw, sy)
    pdf.set_text_color(*C_BLACK)
    pdf.ln(24)

    # ── SECTION 1: Dataset ────────────────────────────────────────────────────
    pdf.sec("1.  Dataset  --  NSL-KDD")
    pdf.body(
        "The NSL-KDD dataset is the benchmark for network intrusion detection research. "
        "It is an improved version of the original KDD Cup 1999 dataset, with duplicate "
        "records removed from the training set and redundant records removed from the "
        "test set. This makes the evaluation more realistic and prevents classifiers from "
        "being biased toward frequently repeated records."
    )
    pdf.kv([
        ("Dataset Name",       "NSL-KDD (Network Security Lab - KDD)"),
        ("Training File",      "KDDTrain+.arff  --  125,973 records"),
        ("Testing File",       "KDDTest+.arff   --  22,544 records"),
        ("Feature Count",      "41 network traffic features per record"),
        ("Target Classes",     "Normal (0)  |  Anomaly / Attack (1)"),
        ("Categorical Cols",   "protocol_type, service, flag"),
        ("Train Class Split",  "Normal: 67,343  |  Anomaly: 58,630"),
        ("File Format",        "ARFF (Attribute-Relation File Format) via scipy.io.arff"),
    ], c1=48)

    pdf.ln(3)
    pdf.callout(
        "The NSL-KDD test set is intentionally harder than the training set -- "
        "it contains attack types not seen during training. This is why the real-world "
        "accuracy (~77%) is lower than KDD'99 results, which is expected and documented."
    )

    # ═════════════════════════════════════════════════════════════════════════
    # PAGE 2  --  DATA PROCESSING + FLOWCHART
    # ═════════════════════════════════════════════════════════════════════════
    pdf.add_page()

    pdf.sec("2.  Data Processing Pipeline")
    pdf.body(
        "Raw ARFF files require several preprocessing steps before the data can be "
        "fed into a machine learning model. The pipeline below mirrors the exact steps "
        "implemented in the project notebook (System.ipynb)."
    )
    pdf.kv([
        ("Step 1  --  Load ARFF",       "scipy.io.arff.loadarff() reads train and test files into NumPy structured arrays"),
        ("Step 2  --  DataFrame",        "pd.DataFrame() converts structured arrays to Pandas DataFrames"),
        ("Step 3  --  Byte Decode",      "All object-type columns decoded from bytes to UTF-8 strings (ARFF artifact)"),
        ("Step 4  --  Label Encoding",   "LabelEncoder fit on COMBINED train+test for 3 categorical columns"),
        ("Step 5  --  Target Encoding",  "class column: 'normal' -> 0, all attack types -> 1 (binary classification)"),
        ("Step 6  --  Feature Split",    "X = all 41 feature columns,  y = class column (drop 'difficulty' if present)"),
        ("Step 7  --  No Scaling (RF)",  "Random Forest does not require feature scaling (used only for SVM)"),
    ], c1=58)

    pdf.ln(4)

    # ── Flowchart ─────────────────────────────────────────────────────────────
    pdf.set_font("Helvetica", "B", 11)
    pdf.set_text_color(*C_DARK)
    pdf.cell(0, 6, "Step-by-Step Data Processing Flowchart",
             new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_draw_color(*C_MID)
    pdf.set_line_width(0.4)
    y_line = pdf.get_y()
    pdf.line(20, y_line, 190, y_line)
    pdf.ln(4)
    pdf.set_text_color(*C_BLACK)

    # Draw the flowchart vertically, 2-column layout
    # Left column: steps 1-4    Right column: steps 5-8
    BW = 78   # box width
    BH = 14   # box height
    GAP = 8   # vertical gap between boxes
    LX = 22   # left column x
    RX = 110  # right column x
    CX = LX + BW + (RX - LX - BW) / 2  # centre x for connection

    start_y = pdf.get_y()

    # Left column boxes
    left_steps = [
        ("1. Load ARFF Files",         "scipy.io.arff.loadarff()"),
        ("2. Convert to DataFrame",    "pd.DataFrame(train_data)"),
        ("3. Decode Byte Strings",     "x.decode('utf-8') for object cols"),
        ("4. Label Encode Categoricals","protocol_type, service, flag"),
    ]

    right_steps = [
        ("5. Encode Target Variable",  "'normal'->0, attacks->1"),
        ("6. Split Features & Target", "X = drop('class')  |  y = class"),
        ("7. Train/Test Already Split", "KDDTrain+ / KDDTest+ used as-is"),
        ("8. Ready for Model",         "X_train (125,973 x 41)  ready"),
    ]

    ly = start_y
    for i, (label, sub) in enumerate(left_steps):
        fill = C_MID if i % 2 == 0 else C_DARK
        pdf.flow_box(LX, ly, BW, BH, label, sub, fill=fill)
        if i < len(left_steps) - 1:
            pdf.arrow(LX + BW / 2, ly + BH, LX + BW / 2, ly + BH + GAP)
        ly += BH + GAP

    ry = start_y
    for i, (label, sub) in enumerate(right_steps):
        fill = C_ACCENT if i % 2 == 0 else (0, 120, 70)
        pdf.flow_box(RX, ry, BW, BH, label, sub, fill=fill)
        if i < len(right_steps) - 1:
            pdf.arrow(RX + BW / 2, ry + BH, RX + BW / 2, ry + BH + GAP)
        ry += BH + GAP

    # Horizontal connector between columns (arrow from bottom of left col to top of right col)
    connector_y = start_y + 3 * (BH + GAP) + BH / 2
    mid_x_left  = LX + BW
    mid_x_right = RX

    pdf.set_draw_color(*C_ORANGE)
    pdf.set_line_width(0.8)
    pdf.line(mid_x_left, connector_y, mid_x_right, connector_y)
    # arrowhead on right
    pdf.line(mid_x_right - 3, connector_y - 2, mid_x_right, connector_y)
    pdf.line(mid_x_right - 3, connector_y + 2, mid_x_right, connector_y)

    # Label the connector
    pdf.set_font("Helvetica", "B", 7)
    pdf.set_text_color(*C_ORANGE)
    cx = (mid_x_left + mid_x_right) / 2
    pdf.set_xy(cx - 12, connector_y - 5)
    pdf.cell(24, 4, "continues", align="C")
    pdf.set_text_color(*C_BLACK)

    # Move below the flowchart
    bottom_y = max(ly, ry) + 4
    pdf.set_y(bottom_y)

    pdf.callout(
        "Key insight: LabelEncoder is fit on COMBINED (train + test) data for the 3 "
        "categorical columns. This ensures both sets share the same integer mappings, "
        "preventing 'unseen category' errors during inference on the test set."
    )

    # ═════════════════════════════════════════════════════════════════════════
    # PAGE 3  --  MODEL TRAINING + RESULTS
    # ═════════════════════════════════════════════════════════════════════════
    pdf.add_page()

    pdf.sec("3.  Model Training  --  Random Forest Classifier")
    pdf.body(
        "A Random Forest classifier is an ensemble of decision trees. Each tree is trained "
        "on a random bootstrap sample of the training data, and predictions are made by "
        "majority voting across all trees. This makes it robust to overfitting, handles "
        "mixed data types well, and requires no feature scaling -- ideal for tabular "
        "network traffic data."
    )
    pdf.kv([
        ("Algorithm",        "RandomForestClassifier (sklearn.ensemble)"),
        ("n_estimators",     "200  --  number of decision trees in the forest"),
        ("max_depth",        "20   --  maximum depth of each tree"),
        ("min_samples_split","5    --  minimum samples required to split a node"),
        ("random_state",     "42   --  fixed seed for reproducibility"),
        ("n_jobs",           "-1   --  use all available CPU cores"),
        ("Input",            "X_train  shape: (125,973 x 41)  --  unscaled features"),
        ("Output",           "Binary label: 0 = Normal,  1 = Anomaly"),
    ], c1=52)

    pdf.ln(4)

    # ── Training flowchart (horizontal) ──────────────────────────────────────
    pdf.set_font("Helvetica", "B", 11)
    pdf.set_text_color(*C_DARK)
    pdf.cell(0, 6, "Model Training & Evaluation Flow",
             new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_draw_color(*C_MID)
    pdf.set_line_width(0.4)
    pdf.line(20, pdf.get_y(), 190, pdf.get_y())
    pdf.ln(4)

    # 5-step horizontal flow
    steps = [
        ("KDDTrain+\nARFF", "Load Data"),
        ("Preprocess\nPipeline", "Encode + Split"),
        ("RF Model\nfit()", "Train Forest"),
        ("KDDTest+\npredict()", "Run Inference"),
        ("Accuracy\nReports", "Evaluate"),
    ]
    n     = len(steps)
    sw    = 28    # step box width
    sh    = 18    # step box height
    gap_h = 8     # horizontal gap
    total = n * sw + (n - 1) * gap_h
    sx0   = 20 + (170 - total) / 2
    sy0   = pdf.get_y()
    fills = [C_DARK, C_MID, C_ACCENT, C_MID, C_DARK]

    for i, ((top, bottom), fill) in enumerate(zip(steps, fills)):
        bx = sx0 + i * (sw + gap_h)
        pdf.set_fill_color(*fill)
        pdf.set_draw_color(*C_DARK)
        pdf.set_line_width(0.4)
        pdf.rect(bx, sy0, sw, sh, "FD")
        pdf.set_font("Helvetica", "B", 7.5)
        pdf.set_text_color(*C_WHITE)
        pdf.set_xy(bx, sy0 + 2)
        pdf.cell(sw, 5, top.split("\n")[0], align="C")
        if "\n" in top:
            pdf.set_xy(bx, sy0 + 6)
            pdf.cell(sw, 4, top.split("\n")[1], align="C")
        pdf.set_font("Helvetica", "", 6.5)
        pdf.set_text_color(200, 230, 255)
        pdf.set_xy(bx, sy0 + 12)
        pdf.cell(sw, 4, bottom, align="C")

        # arrow to next
        if i < n - 1:
            ax = bx + sw
            ay = sy0 + sh / 2
            pdf.set_draw_color(*C_ORANGE)
            pdf.set_line_width(0.7)
            pdf.line(ax, ay, ax + gap_h - 1, ay)
            pdf.line(ax + gap_h - 3, ay - 2, ax + gap_h, ay)
            pdf.line(ax + gap_h - 3, ay + 2, ax + gap_h, ay)

    pdf.set_text_color(*C_BLACK)
    pdf.set_y(sy0 + sh + 6)

    pdf.sec("4.  Evaluation Results on KDDTest+")

    # Classification report table
    cr_headers = ["Class", "Precision", "Recall", "F1-Score", "Support"]
    cr_ws      = [38, 30, 30, 30, 30]

    pdf.set_font("Helvetica", "B", 9.5)
    pdf.set_fill_color(*C_DARK)
    pdf.set_text_color(*C_WHITE)
    for h, w in zip(cr_headers, cr_ws):
        pdf.cell(w, 7, h, border=1, fill=True, align="C")
    pdf.ln()

    cr_data = [
        ("Normal",       "0.66", "0.97", "0.79", "9,711"),
        ("Anomaly",      "0.97", "0.62", "0.76", "12,833"),
        ("Accuracy",     "",     "",     "0.77",  "22,544"),
        ("Macro avg",    "0.81", "0.80", "0.77",  "22,544"),
        ("Weighted avg", "0.83", "0.77", "0.77",  "22,544"),
    ]
    for i, row in enumerate(cr_data):
        bg = C_LGREY if i % 2 == 0 else C_WHITE
        pdf.set_fill_color(*bg)
        for j, (val, w) in enumerate(zip(row, cr_ws)):
            pdf.set_font("Helvetica", "B" if j == 0 else "", 9.5)
            pdf.set_text_color(*C_DARK if j == 0 else C_BLACK)
            pdf.cell(w, 6.5, val, border=1, fill=(i % 2 == 0), align="C")
        pdf.ln()
    pdf.set_text_color(*C_BLACK)

    pdf.ln(3)

    # Confusion matrix (text-based visual)
    pdf.set_font("Helvetica", "B", 10)
    pdf.set_text_color(*C_DARK)
    pdf.cell(0, 6, "Confusion Matrix:", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_text_color(*C_BLACK)

    cm_labels  = ["", "Predicted Normal", "Predicted Anomaly"]
    cm_rows    = [
        ("Actual Normal",  "9,439  (TP)",  "272   (FP)"),
        ("Actual Anomaly", "4,859  (FN)",  "7,974 (TN)"),
    ]
    cw = [44, 60, 60]
    # header
    pdf.set_font("Helvetica", "B", 9)
    pdf.set_fill_color(*C_DARK)
    pdf.set_text_color(*C_WHITE)
    for label, w in zip(cm_labels, cw):
        pdf.cell(w, 7, label, border=1, fill=True, align="C")
    pdf.ln()

    fills_cm = [(C_LIGHT, C_ACCENT), (C_LIGHT, C_LGREY)]
    for i, (row_label, col1, col2) in enumerate(cm_rows):
        pdf.set_font("Helvetica", "B", 9)
        pdf.set_fill_color(*C_DARK)
        pdf.set_text_color(*C_WHITE)
        pdf.cell(cw[0], 7, row_label, border=1, fill=True, align="C")

        for j, (val, fill) in enumerate(zip([col1, col2], fills_cm[i])):
            pdf.set_fill_color(*fill)
            pdf.set_text_color(*C_BLACK)
            pdf.set_font("Helvetica", "", 9)
            pdf.cell(cw[j + 1], 7, val, border=1, fill=True, align="C")
        pdf.ln()

    pdf.set_text_color(*C_BLACK)
    pdf.ln(4)

    pdf.callout(
        "77.24% accuracy is the expected realistic result for NSL-KDD. "
        "The model achieves very high precision (0.97) for anomaly detection, "
        "meaning almost every flagged connection is a real attack. "
        "Lower recall (0.62) indicates some attacks are missed -- a known "
        "challenge with the NSL-KDD test set which includes novel attack types."
    )

    # Save
    pdf.output(OUT)
    print(f"[OK] PDF saved: {os.path.abspath(OUT)}")


if __name__ == "__main__":
    build()
