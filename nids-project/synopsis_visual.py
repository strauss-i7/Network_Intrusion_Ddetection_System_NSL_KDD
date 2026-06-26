"""
synopsis_visual.py
------------------
Visual 3-page synopsis with flowcharts and diagrams.
Sections: Intro, Problem, Aims, Methodology, Results, Scope & Limitations
Run: python synopsis_visual.py
"""

from fpdf import FPDF
from fpdf.enums import XPos, YPos
from datetime import date
import os

OUT = "NIDS_Synopsis_Final.pdf"

# Palette
DARK   = (10,  25,  65)
MID    = (30,  90, 185)
TEAL   = (0,  150, 130)
GREEN  = (0,  155,  80)
ORANGE = (215, 100,  20)
RED    = (185,  35,  35)
LIGHT  = (220, 232, 252)
WHITE  = (255, 255, 255)
BLACK  = (22,  22,  22)
GREY   = (105, 105, 105)
LGREY  = (245, 246, 250)
BDR    = (185, 205, 235)
YELLOW = (220, 175,  20)


class PDF(FPDF):
    def __init__(self):
        super().__init__(orientation="P", unit="mm", format="A4")
        self.set_auto_page_break(auto=True, margin=15)
        self.set_margins(18, 18, 18)

    def header(self):
        if self.page_no() == 1:
            return
        self.set_fill_color(*DARK)
        self.rect(0, 0, 210, 8, "F")
        self.set_y(10)
        self.set_font("Helvetica", "I", 6.5)
        self.set_text_color(*LIGHT)
        self.cell(0, 0, "NIDS Using Machine Learning  |  Project Synopsis", align="C")
        self.set_text_color(*BLACK)
        self.ln(4)

    def footer(self):
        self.set_y(-12)
        self.set_draw_color(*MID)
        self.set_line_width(0.25)
        self.line(18, self.get_y(), 192, self.get_y())
        self.ln(1)
        self.set_font("Helvetica", "I", 7)
        self.set_text_color(*GREY)
        self.cell(0, 4,
            f"Page {self.page_no()}  |  Network Intrusion Detection System  |  "
            f"{date.today().strftime('%B %Y')}", align="C")
        self.set_text_color(*BLACK)

    # ─── section header ───────────────────────────────────────────────────────
    def sec(self, title, color=None):
        color = color or MID
        self.ln(4)
        # filled pill-style bar
        by = self.get_y()
        self.set_fill_color(*color)
        self.rect(18, by, 174, 8, "F")
        self.set_xy(18, by)
        self.set_font("Helvetica", "B", 10)
        self.set_text_color(*WHITE)
        self.cell(174, 8, f"  {title}", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.set_text_color(*BLACK)
        self.ln(1.5)

    def body(self, txt, sz=9.2):
        self.set_font("Helvetica", "", sz)
        self.set_text_color(*BLACK)
        self.set_x(18)
        self.multi_cell(174, 5.3, txt)
        self.ln(0.8)

    def bullets(self, items, sz=9):
        self.set_font("Helvetica", "", sz)
        self.set_text_color(*BLACK)
        for item in items:
            self.set_x(21)
            self.cell(5, 5.3, "-")
            self.set_x(26)
            self.multi_cell(164, 5.3, item)

    # ─── stat card row ────────────────────────────────────────────────────────
    def stat_row(self, stats, colors=None):
        n  = len(stats)
        bw = 174 // n
        sy = self.get_y()
        sx = 18
        colors = colors or [DARK] * n
        for (val, lbl), col in zip(stats, colors):
            self.set_fill_color(*col)
            self.rect(sx, sy, bw - 2, 17, "F")
            self.set_xy(sx, sy + 1.5)
            self.set_font("Helvetica", "B", 13)
            self.set_text_color(*WHITE)
            self.cell(bw - 2, 7, val, align="C")
            self.set_xy(sx, sy + 10)
            self.set_font("Helvetica", "", 6.8)
            self.set_text_color(185, 215, 255)
            self.cell(bw - 2, 4, lbl, align="C")
            sx += bw
        self.set_text_color(*BLACK)
        self.ln(20)

    # ─── flowchart box ────────────────────────────────────────────────────────
    def fbox(self, x, y, w, h, title, sub="", fill=MID, tc=WHITE):
        self.set_fill_color(*fill)
        self.set_draw_color(*DARK)
        self.set_line_width(0.3)
        self.rect(x, y, w, h, "FD")
        self.set_font("Helvetica", "B", 8)
        self.set_text_color(*tc)
        ty = y + h / 2 - (4 if sub else 2.5)
        self.set_xy(x, ty)
        self.cell(w, 5, title, align="C")
        if sub:
            self.set_font("Helvetica", "", 6.5)
            self.set_text_color(200, 230, 255) if fill != WHITE else self.set_text_color(*GREY)
            self.set_xy(x, ty + 5)
            self.cell(w, 4, sub, align="C")
        self.set_text_color(*BLACK)

    def arrow_down(self, x, y1, y2, col=DARK):
        self.set_draw_color(*col)
        self.set_line_width(0.5)
        self.line(x, y1, x, y2 - 2)
        self.line(x - 2, y2 - 4, x, y2)
        self.line(x + 2, y2 - 4, x, y2)

    def arrow_right(self, x1, x2, y, col=ORANGE):
        self.set_draw_color(*col)
        self.set_line_width(0.6)
        self.line(x1, y, x2 - 2, y)
        self.line(x2 - 4, y - 2, x2, y)
        self.line(x2 - 4, y + 2, x2, y)

    def htable(self, headers, rows, col_ws, hfill=DARK):
        self.set_font("Helvetica", "B", 8.5)
        self.set_fill_color(*hfill)
        self.set_text_color(*WHITE)
        self.set_draw_color(*BDR)
        self.set_line_width(0.2)
        self.set_x(18)
        for h, w in zip(headers, col_ws):
            self.cell(w, 6.5, f"  {h}", border=1, fill=True)
        self.ln()
        for i, row in enumerate(rows):
            bg = LGREY if i % 2 == 0 else WHITE
            self.set_fill_color(*bg)
            self.set_x(18)
            for j, (val, w) in enumerate(zip(row, col_ws)):
                self.set_font("Helvetica", "B" if j == 0 else "", 8.5)
                self.set_text_color(*DARK if j == 0 else BLACK)
                self.cell(w, 6, f"  {val}", border=1, fill=(i % 2 == 0))
            self.ln()
        self.set_text_color(*BLACK)

    def callout(self, txt, bg=LIGHT, fg=DARK):
        self.set_fill_color(*bg)
        self.set_draw_color(*MID)
        self.set_line_width(0.3)
        self.set_font("Helvetica", "I", 8.8)
        self.set_text_color(*fg)
        self.set_x(18)
        self.multi_cell(174, 5.5, f"  {txt}", border=1, fill=True)
        self.set_text_color(*BLACK)
        self.ln(1.5)


# ═════════════════════════════════════════════════════════════════════════════
def build():
    pdf = PDF()

    # ══════════════════════════════════════════════════════════════════════════
    # PAGE 1  --  COVER STRIP + INTRO + PROBLEM STATEMENT
    # ══════════════════════════════════════════════════════════════════════════
    pdf.add_page()

    # Top banner
    pdf.set_fill_color(*DARK)
    pdf.rect(0, 0, 210, 40, "F")
    pdf.set_fill_color(*MID)
    pdf.rect(0, 37, 210, 4, "F")

    pdf.set_xy(0, 7)
    pdf.set_font("Helvetica", "B", 18)
    pdf.set_text_color(*WHITE)
    pdf.cell(210, 9, "Network Intrusion Detection System", align="C",
             new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_font("Helvetica", "", 10)
    pdf.set_text_color(160, 205, 255)
    pdf.cell(210, 6, "Using Machine Learning  |  Random Forest on NSL-KDD Dataset", align="C",
             new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_font("Helvetica", "B", 8)
    pdf.set_text_color(100, 160, 230)
    pdf.cell(210, 6, "Project Synopsis  |  B.Tech / M.Tech  |  Computer Science & Engineering",
             align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    pdf.set_text_color(*BLACK)
    pdf.set_y(46)

    # Key stats
    pdf.stat_row(
        [("125,973", "Training Records"),
         ("22,544",  "Test Records"),
         ("41",      "KDD Features"),
         ("3",       "ML Models"),
         ("77.24%",  "RF Accuracy")],
        colors=[DARK, MID, TEAL, GREEN, ORANGE]
    )

    # SECTION 1 — Introduction & Background
    pdf.sec("1.  Introduction and Background", color=MID)
    pdf.body(
        "The explosive growth of internet connectivity has made networks a prime target for "
        "malicious activity. Cyber attacks including Denial of Service (DoS), port scanning, "
        "remote exploits, and unauthorised access cost organisations billions annually. "
        "Traditional signature-based Intrusion Detection Systems (IDS) rely on pre-defined "
        "attack patterns and are blind to novel, zero-day threats."
    )
    pdf.body(
        "Machine Learning (ML) offers a data-driven alternative: models learn the statistical "
        "fingerprint of normal traffic and flag deviations as potential intrusions -- without "
        "requiring manual rule updates. This project builds an ML-powered NIDS using the "
        "NSL-KDD benchmark dataset and a Random Forest ensemble classifier."
    )

    # Two-column: normal IDS vs ML IDS
    cy = pdf.get_y()
    lx, rx = 18, 107
    cw = 87
    ch = 28

    pdf.set_fill_color(*LGREY)
    pdf.set_draw_color(*BDR)
    pdf.set_line_width(0.2)
    pdf.rect(lx, cy, cw, ch, "FD")
    pdf.rect(rx, cy, cw, ch, "FD")

    # left header
    pdf.set_fill_color(*RED)
    pdf.rect(lx, cy, cw, 6.5, "F")
    pdf.set_xy(lx, cy)
    pdf.set_font("Helvetica", "B", 8.5)
    pdf.set_text_color(*WHITE)
    pdf.cell(cw, 6.5, "  Traditional Signature IDS", border=0)

    # right header
    pdf.set_fill_color(*GREEN)
    pdf.rect(rx, cy, cw, 6.5, "F")
    pdf.set_xy(rx, cy)
    pdf.cell(cw, 6.5, "  ML-Based NIDS (This Project)", border=0,
             new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_text_color(*BLACK)

    left_pts  = ["Requires manual signature updates", "Fails on zero-day attacks",
                 "High maintenance cost"]
    right_pts = ["Learns patterns automatically",   "Detects novel attack types",
                 "Reproducible & scalable"]
    for lp, rp in zip(left_pts, right_pts):
        pdf.set_font("Helvetica", "", 8.2)
        pdf.set_xy(lx + 3, pdf.get_y() + 1.5)
        pdf.set_text_color(*RED)
        pdf.cell(3, 5, "x")
        pdf.set_text_color(*BLACK)
        pdf.cell(cw - 6, 5, lp)
        pdf.set_xy(rx + 3, pdf.get_y())
        pdf.set_text_color(*GREEN)
        pdf.cell(3, 5, "v")
        pdf.set_text_color(*BLACK)
        pdf.cell(cw - 6, 5, rp, new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    pdf.set_y(cy + ch + 3)

    # SECTION 2 — Problem Statement
    pdf.sec("2.  Statement of the Problem", color=ORANGE)
    pdf.body(
        "Despite active research, three key problems remain unsolved in practical NIDS deployment:"
    )

    problems = [
        ("Zero-Day Blind Spot",
         "Signature-based systems cannot detect attacks that have no pre-existing pattern, "
         "leaving networks exposed to novel and evolving threats."),
        ("Unrealistic Benchmarks",
         "Most ML research uses the outdated KDD'99 dataset (inflated by duplicates) "
         "producing over-optimistic results that do not hold in real-world conditions."),
        ("Deployment Gap",
         "Published ML models exist only as isolated code. There is no accessible tool "
         "for analysts to upload network logs and receive instant anomaly predictions."),
    ]

    by = pdf.get_y()
    bw = 174 / 3
    bh = 22
    fills = [RED, ORANGE, MID]
    for i, (title, desc) in enumerate(problems):
        bx = 18 + i * bw
        pdf.set_fill_color(*fills[i])
        pdf.rect(bx, by, bw - 2, bh, "F")
        pdf.set_xy(bx, by + 1.5)
        pdf.set_font("Helvetica", "B", 8)
        pdf.set_text_color(*WHITE)
        pdf.cell(bw - 2, 5, title, align="C")
        pdf.set_xy(bx + 1, by + 7)
        pdf.set_font("Helvetica", "", 6.8)
        pdf.set_text_color(220, 235, 255)
        pdf.multi_cell(bw - 4, 4, desc)

    pdf.set_text_color(*BLACK)
    pdf.set_y(by + bh + 3)

    # ══════════════════════════════════════════════════════════════════════════
    # PAGE 2  --  AIMS & METHODOLOGY FLOWCHART
    # ══════════════════════════════════════════════════════════════════════════
    pdf.add_page()

    # SECTION 3 — Aims & Objectives
    pdf.sec("3.  Aim and Objectives", color=TEAL)

    pdf.body(
        "Aim: To develop an ML-based NIDS that classifies network connection records from "
        "user-supplied CSV files as Normal or Anomalous, evaluated on the NSL-KDD benchmark."
    )

    objs = [
        ("Preprocess",   "Decode ARFF bytes, label-encode categorical features, binary-map target variable."),
        ("Train",        "Train Random Forest, SVM, and Gradient Boosting on KDDTrain+ (125,973 records)."),
        ("Evaluate",     "Measure accuracy, precision, recall, F1-score, and confusion matrix on KDDTest+."),
        ("Deploy",       "Serialise the best model with Joblib for instant inference via REST API."),
    ]

    oy  = pdf.get_y()
    owx = 174 / 4
    fills4 = [MID, TEAL, GREEN, DARK]
    for i, (label, desc) in enumerate(objs):
        ox = 18 + i * owx
        pdf.set_fill_color(*fills4[i])
        pdf.rect(ox, oy, owx - 2, 8, "F")
        pdf.set_xy(ox, oy)
        pdf.set_font("Helvetica", "B", 8)
        pdf.set_text_color(*WHITE)
        pdf.cell(owx - 2, 8, f"O{i+1}: {label}", align="C")
    pdf.set_text_color(*BLACK)
    pdf.set_y(oy + 9)

    for i, (label, desc) in enumerate(objs):
        ox = 18 + i * owx
        pdf.set_xy(ox, pdf.get_y())
        pdf.set_font("Helvetica", "", 7.2)
        pdf.set_text_color(*BLACK)
        # Use multi_cell with fixed width
        saved_y = pdf.get_y()
        pdf.set_x(ox + 1)
        pdf.multi_cell(owx - 4, 4, desc)
        # Reset y to max
    pdf.set_y(saved_y + 16)

    pdf.ln(1)

    # SECTION 4 — Methodology (vertical flowchart)
    pdf.sec("4.  Methodology", color=DARK)
    pdf.body("The full pipeline from raw ARFF data to predictions in 6 steps:")

    # --- Flowchart ---
    steps = [
        (MID,    "STEP 1",  "Load ARFF Data",
                 "scipy.io.arff  ->  train: 125,973 rows  |  test: 22,544 rows"),
        (TEAL,   "STEP 2",  "Decode + Clean",
                 "Byte-decode object cols  |  no missing values in NSL-KDD"),
        (GREEN,  "STEP 3",  "Label Encode",
                 "LabelEncoder on protocol_type, service, flag (fit: train + test combined)"),
        (ORANGE, "STEP 4",  "Target Encoding",
                 "'normal' -> 0  |  all attack types (DoS, Probe, R2L, U2R) -> 1"),
        (DARK,   "STEP 5",  "Train ML Models",
                 "Random Forest  |  SVM (scaled)  |  Gradient Boosting  on X_train"),
        (MID,    "STEP 6",  "Evaluate + Save",
                 "Metrics on KDDTest+  |  joblib.dump(rf_model.pkl, label_encoders.pkl)"),
    ]

    # two-column flowchart  (3 left, 3 right with horizontal connector)
    BW = 78
    BH = 14
    VGAP = 6
    LX = 18
    RX = 114
    start_y = pdf.get_y()

    ly = start_y
    for i, (fill, badge, title, sub) in enumerate(steps[:3]):
        pdf.fbox(LX, ly, BW, BH, title, sub, fill=fill)
        # badge
        pdf.set_fill_color(*DARK)
        pdf.rect(LX, ly, 14, BH, "F")
        pdf.set_xy(LX, ly + BH / 2 - 2.5)
        pdf.set_font("Helvetica", "B", 6.5)
        pdf.set_text_color(*WHITE)
        pdf.cell(14, 5, badge, align="C")
        pdf.set_text_color(*BLACK)
        if i < 2:
            pdf.arrow_down(LX + BW / 2, ly + BH, ly + BH + VGAP, col=DARK)
        ly += BH + VGAP

    ry = start_y
    for i, (fill, badge, title, sub) in enumerate(steps[3:]):
        pdf.fbox(RX, ry, BW, BH, title, sub, fill=fill)
        # badge
        pdf.set_fill_color(*DARK)
        pdf.rect(RX, ry, 14, BH, "F")
        pdf.set_xy(RX, ry + BH / 2 - 2.5)
        pdf.set_font("Helvetica", "B", 6.5)
        pdf.set_text_color(*WHITE)
        pdf.cell(14, 5, badge, align="C")
        pdf.set_text_color(*BLACK)
        if i < 2:
            pdf.arrow_down(RX + BW / 2, ry + BH, ry + BH + VGAP, col=DARK)
        ry += BH + VGAP

    # Horizontal connector (bottom of left col -> top of right col)
    conn_y = start_y + 2 * (BH + VGAP) + BH / 2
    pdf.arrow_right(LX + BW, RX, conn_y, col=ORANGE)
    # label
    cx = LX + BW + (RX - LX - BW) / 2
    pdf.set_xy(cx - 10, conn_y - 5)
    pdf.set_font("Helvetica", "B", 6.5)
    pdf.set_text_color(*ORANGE)
    pdf.cell(20, 4, "continues", align="C")
    pdf.set_text_color(*BLACK)

    pdf.set_y(max(ly, ry) + 3)

    # ══════════════════════════════════════════════════════════════════════════
    # PAGE 3  --  RESULTS + SCOPE & LIMITATIONS
    # ══════════════════════════════════════════════════════════════════════════
    pdf.add_page()

    # SECTION 5 — Results
    pdf.sec("5.  Results", color=GREEN)
    pdf.body("All three models were evaluated on the official KDDTest+ (22,544 records):")

    # Model comparison table
    pdf.htable(
        headers=["Model",           "Accuracy", "Precision", "Recall", "F1-Score"],
        rows=[
            ("Random Forest (Official KDD Split)", "77.24%", "0.97", "0.62", "0.76"),
            ("Gradient Boosting",                  "~76%",   "~0.93","~0.63","~0.75"),
            ("SVM / RBF Kernel",                   "~74%",   "~0.90","~0.60","~0.72"),
            ("Random Forest (80/20 Random Split)*","~99%",   "0.99", "0.99", "0.99"),
        ],
        col_ws=[68, 22, 24, 22, 22],
        hfill=DARK
    )
    pdf.set_font("Helvetica", "I", 7.5)
    pdf.set_text_color(*GREY)
    pdf.set_x(18)
    pdf.cell(0, 4, "* 80/20 random split shares distribution with training -- inflated accuracy. Official KDDTest+ is harder by design.")
    pdf.set_text_color(*BLACK)
    pdf.ln(3)

    # Confusion matrix visual
    pdf.set_font("Helvetica", "B", 9)
    pdf.set_text_color(*DARK)
    pdf.cell(0, 5, "Confusion Matrix  --  Random Forest on KDDTest+",
             new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_text_color(*BLACK)

    # Draw 2x2 confusion matrix as coloured boxes
    cm_x  = 18
    cm_y  = pdf.get_y() + 2
    cw_   = 42
    ch_   = 18

    labels_h = ["", "Predicted: Normal", "Predicted: Anomaly"]
    labels_v = ["Actual: Normal", "Actual: Anomaly"]
    cm_vals  = [("9,439 (TP)", GREEN), ("272 (FP)", ORANGE),
                ("4,859 (FN)", RED),   ("7,974 (TN)", TEAL)]

    # header row
    pdf.set_xy(cm_x, cm_y)
    pdf.set_font("Helvetica", "B", 7.5)
    pdf.set_fill_color(*DARK)
    pdf.set_text_color(*WHITE)
    pdf.cell(38, 7, "", border=1, fill=True)
    for lh in labels_h[1:]:
        pdf.cell(cw_, 7, f"  {lh}", border=1, fill=True)
    pdf.ln()

    for r in range(2):
        pdf.set_xy(cm_x, cm_y + 7 + r * ch_)
        pdf.set_fill_color(*DARK)
        pdf.set_text_color(*WHITE)
        pdf.set_font("Helvetica", "B", 7.5)
        pdf.cell(38, ch_, f"  {labels_v[r]}", border=1, fill=True)
        for c in range(2):
            val, col = cm_vals[r * 2 + c]
            pdf.set_fill_color(*col)
            pdf.set_text_color(*WHITE)
            pdf.set_font("Helvetica", "B", 10)
            pdf.cell(cw_, ch_, val, border=1, fill=True, align="C")
        pdf.ln()

    pdf.set_text_color(*BLACK)

    # key insight callout next to matrix
    pdf.set_y(cm_y)
    pdf.set_x(18 + 38 + 2 * cw_ + 4)
    insight_x = 18 + 38 + 2 * cw_ + 4
    insight_w = 192 - insight_x
    insight_y = cm_y

    pdf.set_fill_color(*LIGHT)
    pdf.set_draw_color(*MID)
    pdf.set_line_width(0.3)
    pdf.rect(insight_x, insight_y, insight_w, 7 + 2 * ch_, "FD")
    pdf.set_xy(insight_x + 1, insight_y + 2)
    pdf.set_font("Helvetica", "B", 7.5)
    pdf.set_text_color(*DARK)
    pdf.multi_cell(insight_w - 2, 5,
        "High Precision (0.97):\nAlmost every flagged\nconnection is a real\nattack.\n\n"
        "Lower Recall (0.62):\nSome novel attacks\nmissed -- expected\nfor NSL-KDD.")
    pdf.set_text_color(*BLACK)

    pdf.set_y(cm_y + 7 + 2 * ch_ + 4)

    # SECTION 6 — Scope & Limitations
    pdf.sec("6.  Scope and Limitations", color=ORANGE)

    # Two-column layout
    sw  = 86
    sgp = 2
    sy2 = pdf.get_y()

    scope = [
        "NSL-KDD dataset (official train + test split)",
        "Binary classification: Normal vs. Anomaly",
        "Three ML algorithms compared under same setup",
        "Batch analysis of CSV files via REST API",
        "Reproducible pipeline -- train in under 2 min",
    ]
    limits = [
        "1999-era simulated data -- no modern IoT/cloud attacks",
        "Binary output omits subtype (DoS, Probe, R2L, U2R)",
        "77% accuracy needs human review before production",
        "Static model -- no retraining for concept drift",
        "No real-time packet capture (batch CSV only)",
    ]

    # Scope header
    pdf.set_fill_color(*TEAL)
    pdf.rect(18, sy2, sw, 7, "F")
    pdf.set_xy(18, sy2)
    pdf.set_font("Helvetica", "B", 8.5)
    pdf.set_text_color(*WHITE)
    pdf.cell(sw, 7, "  Scope", border=0)

    # Limitations header
    pdf.set_fill_color(*RED)
    rx2 = 18 + sw + sgp
    pdf.rect(rx2, sy2, sw, 7, "F")
    pdf.set_xy(rx2, sy2)
    pdf.cell(sw, 7, "  Limitations", border=0,
             new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_text_color(*BLACK)

    for i, (s, l) in enumerate(zip(scope, limits)):
        bg = LGREY if i % 2 == 0 else WHITE
        pdf.set_fill_color(*bg)
        pdf.set_draw_color(*BDR)
        pdf.set_line_width(0.15)
        pdf.set_font("Helvetica", "", 8.5)
        pdf.set_text_color(*BLACK)
        pdf.cell(sw, 7, f"  - {s}", border=1, fill=True)
        pdf.cell(sgp, 7, "", border=0)
        pdf.cell(sw, 7, f"  - {l}", border=1, fill=True,
                 new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    pdf.ln(3)
    pdf.callout(
        "This project demonstrates that a Random Forest classifier trained on real NSL-KDD "
        "network traffic data can achieve 97% precision on anomaly detection -- making it "
        "a reliable tool for flagging genuine intrusion attempts with minimal false alarms.",
        bg=LIGHT, fg=DARK
    )

    # ─── save ─────────────────────────────────────────────────────────────────
    pdf.output(OUT)
    print(f"[OK] Saved: {os.path.abspath(OUT)}")


if __name__ == "__main__":
    build()
