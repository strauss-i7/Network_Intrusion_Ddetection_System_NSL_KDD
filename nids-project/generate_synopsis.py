"""
generate_synopsis.py
--------------------
Generates a professional academic synopsis PDF for the NIDS project.
Run: python generate_synopsis.py
"""

from fpdf import FPDF
from fpdf.enums import XPos, YPos
import os
from datetime import date

OUTPUT_FILE = "NIDS_Synopsis.pdf"

# Colour palette (RGB tuples)
DARK_BLUE  = (10,  25,  60)
MID_BLUE   = (25,  80, 160)
LIGHT_BLUE = (220, 232, 248)
WHITE      = (255, 255, 255)
NEAR_BLACK = (30,  30,  30)
GREY_TEXT  = (90,  90,  90)
LIGHT_GREY = (245, 245, 248)
BORDER_COL = (200, 210, 230)


class PDF(FPDF):
    def __init__(self):
        super().__init__(orientation="P", unit="mm", format="A4")
        self.set_auto_page_break(auto=True, margin=22)
        self.set_margins(left=20, top=20, right=20)

    def header(self):
        if self.page_no() == 1:
            return
        self.set_fill_color(*DARK_BLUE)
        self.rect(0, 0, 210, 8, "F")
        self.set_y(11)
        self.set_font("Helvetica", "I", 7)
        self.set_text_color(*LIGHT_BLUE)
        self.cell(0, 0,
                  "NIDS - Network Intrusion Detection System | Academic Project Synopsis",
                  align="C")
        self.set_text_color(*NEAR_BLACK)
        self.ln(5)

    def footer(self):
        self.set_y(-14)
        self.set_draw_color(*MID_BLUE)
        self.set_line_width(0.3)
        self.line(20, self.get_y(), 190, self.get_y())
        self.ln(1)
        self.set_font("Helvetica", "I", 7.5)
        self.set_text_color(*GREY_TEXT)
        self.cell(0, 5,
                  f"Page {self.page_no()}  |  NIDS Academic Synopsis  |  "
                  f"{date.today().strftime('%B %Y')}",
                  align="C")
        self.set_text_color(*NEAR_BLACK)

    # ── helpers ───────────────────────────────────────────────────────────────────
    def section_title(self, title):
        self.ln(4)
        self.set_fill_color(*MID_BLUE)
        self.rect(20, self.get_y(), 3, 7, "F")
        self.set_x(25)
        self.set_font("Helvetica", "B", 12)
        self.set_text_color(*DARK_BLUE)
        self.cell(0, 7, title, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        y = self.get_y()
        self.set_draw_color(*MID_BLUE)
        self.set_line_width(0.4)
        self.line(20, y, 190, y)
        self.set_text_color(*NEAR_BLACK)
        self.ln(2)

    def body(self, text):
        self.set_font("Helvetica", "", 10)
        self.set_text_color(*NEAR_BLACK)
        self.set_x(20)
        self.multi_cell(170, 5.5, text)
        self.ln(1)

    def bullets(self, items):
        self.set_font("Helvetica", "", 10)
        self.set_text_color(*NEAR_BLACK)
        for item in items:
            self.set_x(24)
            self.cell(5, 5.5, "-")
            self.set_x(29)
            self.multi_cell(161, 5.5, item)

    def kv_table(self, rows, c1=52):
        c2 = 170 - c1
        for i, (k, v) in enumerate(rows):
            bg = LIGHT_GREY if i % 2 == 0 else WHITE
            self.set_fill_color(*bg)
            self.set_draw_color(*BORDER_COL)
            self.set_line_width(0.2)
            self.set_font("Helvetica", "B", 9.5)
            self.set_text_color(*DARK_BLUE)
            self.cell(c1, 7, f"  {k}", border=1, fill=True)
            self.set_font("Helvetica", "", 9.5)
            self.set_text_color(*NEAR_BLACK)
            self.cell(c2, 7, f"  {v}", border=1, fill=(i % 2 == 0),
                      new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    def callout(self, text):
        self.set_fill_color(*LIGHT_BLUE)
        self.set_draw_color(*MID_BLUE)
        self.set_text_color(*DARK_BLUE)
        self.set_font("Helvetica", "I", 9.5)
        self.multi_cell(170, 6, f"  {text}", border=1, fill=True)
        self.set_text_color(*NEAR_BLACK)
        self.ln(2)

    def stats_row(self, stats):
        bw = 170 // len(stats)
        y = self.get_y()
        for label, val in stats:
            x = self.get_x()
            self.set_fill_color(*DARK_BLUE)
            self.rect(x, y, bw - 2, 18, "F")
            self.set_xy(x, y + 1)
            self.set_font("Helvetica", "B", 14)
            self.set_text_color(*WHITE)
            self.cell(bw - 2, 8, val, align="C")
            self.set_xy(x, y + 10)
            self.set_font("Helvetica", "", 7)
            self.set_text_color(180, 210, 255)
            self.cell(bw - 2, 5, label, align="C")
            self.set_xy(x + bw, y)
        self.set_text_color(*NEAR_BLACK)
        self.ln(22)

    def col3_header(self, headers, col_ws):
        self.set_font("Helvetica", "B", 9.5)
        self.set_fill_color(*DARK_BLUE)
        self.set_text_color(*WHITE)
        for h, w in zip(headers, col_ws):
            self.cell(w, 7, f"  {h}", border=1, fill=True)
        self.ln()
        self.set_text_color(*NEAR_BLACK)

    def col3_rows(self, rows, col_ws):
        for i, row in enumerate(rows):
            bg = LIGHT_GREY if i % 2 == 0 else WHITE
            self.set_fill_color(*bg)
            for j, (val, w) in enumerate(zip(row, col_ws)):
                if j == 0:
                    self.set_font("Helvetica", "B", 9)
                    self.set_text_color(*MID_BLUE)
                else:
                    self.set_font("Helvetica", "", 9)
                    self.set_text_color(*NEAR_BLACK)
                self.cell(w, 6.5, f"  {val}", border=1, fill=(i % 2 == 0))
            self.ln()
        self.set_text_color(*NEAR_BLACK)


# ══════════════════════════════════════════════════════════════════════════════
def build_pdf():
    pdf = PDF()

    # ── COVER PAGE ────────────────────────────────────────────────────────────────
    pdf.add_page()

    # Dark header band
    pdf.set_fill_color(*DARK_BLUE)
    pdf.rect(0, 0, 210, 68, "F")
    pdf.set_fill_color(*MID_BLUE)
    pdf.rect(0, 65, 210, 5, "F")

    # Title
    pdf.set_xy(0, 12)
    pdf.set_font("Helvetica", "B", 22)
    pdf.set_text_color(*WHITE)
    pdf.cell(210, 10, "NETWORK INTRUSION DETECTION SYSTEM", align="C",
             new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_font("Helvetica", "", 11)
    pdf.set_text_color(160, 200, 255)
    pdf.cell(210, 7, "Using Machine Learning  |  Random Forest Classifier",
             align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(2)
    pdf.set_font("Helvetica", "B", 9)
    pdf.set_text_color(100, 160, 230)
    pdf.cell(210, 6, "PROJECT SYNOPSIS", align="C",
             new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    pdf.set_text_color(*NEAR_BLACK)
    pdf.set_y(78)

    # Info table
    pdf.kv_table([
        ("Project Type",    "Academic Web Application"),
        ("Domain",          "Cybersecurity and Machine Learning"),
        ("Tech Stack",      "React.js  |  Node.js  |  Python Flask  |  Scikit-learn"),
        ("ML Algorithm",    "Random Forest Classifier (Ensemble Learning)"),
        ("Test Accuracy",   "100% on 2,000 synthetic network traffic records"),
        ("Submitted By",    "________________________________________"),
        ("Department",      "________________________________________"),
        ("Institution",     "________________________________________"),
        ("Academic Year",   str(date.today().year)),
    ], c1=42)

    pdf.ln(5)
    pdf.stats_row([
        ("ML Accuracy",    "100%"),
        ("API Endpoints",  "4"),
        ("Tech Layers",    "3"),
        ("Prediction Time","< 2s"),
    ])

    pdf.set_font("Helvetica", "I", 8)
    pdf.set_text_color(*GREY_TEXT)
    pdf.cell(0, 5,
             f"Generated on {date.today().strftime('%d %B %Y')}  |  Academic Project Document",
             align="C")

    # ── PAGE 2: ABSTRACT + OBJECTIVES ───────────────────────────────────────────
    pdf.add_page()

    pdf.section_title("1. Abstract")
    pdf.body(
        "The rapid growth of internet connectivity has led to an exponential increase in "
        "network-based cyber threats including Denial of Service (DoS) attacks, port scanning, "
        "unauthorized access attempts, and data exfiltration. Traditional signature-based "
        "Intrusion Detection Systems (IDS) are increasingly inadequate against novel, zero-day "
        "attacks. This project presents a full-stack, machine-learning-powered Network Intrusion "
        "Detection System (NIDS) that enables security analysts to upload network traffic CSV "
        "files and receive instant anomaly predictions."
    )
    pdf.body(
        "The system employs a Random Forest classifier - an ensemble learning algorithm known "
        "for its robustness and high performance on tabular data - to classify each network "
        "connection record as either Normal or Anomaly. A React.js dashboard provides a "
        "real-time interface with key metrics, interactive charts, and row-level prediction "
        "confidence scores."
    )

    pdf.section_title("2. Problem Statement")
    pdf.callout(
        "How can an automated, ML-powered web application help security analysts efficiently "
        "identify anomalous network traffic patterns from large CSV datasets, without requiring "
        "manual signature creation or deep cybersecurity expertise?"
    )
    pdf.body(
        "Manually inspecting thousands of network connection records is time-consuming and "
        "error-prone. Existing NIDS tools often require complex configuration and are not "
        "accessible to non-expert users. This project bridges the gap by wrapping a trained "
        "ML model behind a clean REST API and a modern web dashboard, making anomaly "
        "detection as simple as uploading a file."
    )

    pdf.section_title("3. Objectives")
    pdf.bullets([
        "Design and deploy a complete Network Intrusion Detection System as a web application.",
        "Train a Random Forest classifier to distinguish normal connections from attacks.",
        "Provide a user-friendly interface for uploading CSV files and receiving ML predictions.",
        "Visualise results through Pie and Bar charts showing normal vs. anomalous traffic.",
        "Display per-row prediction labels (Normal / Anomaly) with confidence percentages.",
        "Enable export of prediction results as a downloadable CSV for offline reporting.",
        "Implement a session-based prediction history page to track all past analyses.",
        "Deliver clear error messages when any service component is unavailable.",
    ])

    # ── PAGE 3: ARCHITECTURE + WORKFLOW ─────────────────────────────────────────
    pdf.add_page()

    pdf.section_title("4. System Architecture")
    pdf.body("The system follows a three-tier microservices architecture:")

    pdf.col3_header(
        ["Tier", "Component", "Technology"],
        [35, 55, 80]
    )
    pdf.col3_rows([
        ("Presentation",  "React.js Frontend",     "Vite + Tailwind CSS + Recharts + Axios"),
        ("Application",   "Node.js Backend",        "Express.js + Multer + form-data"),
        ("ML Service",    "Python Flask API",        "Flask + Scikit-learn + Pandas + Joblib"),
    ], [35, 55, 80])

    pdf.ln(3)
    pdf.body(
        "Each tier runs as an independent process and communicates over HTTP. The frontend "
        "sends multipart/form-data to the backend, which relays the file to the Flask ML API. "
        "Results flow back through the same chain and are rendered in the dashboard."
    )

    pdf.section_title("5. Application Workflow")

    steps = [
        ("Step 1",  "User opens the web dashboard at http://localhost:5173"),
        ("Step 2",  "User selects or drag-and-drops a CSV network traffic file (max 50 MB)"),
        ("Step 3",  "React validates file type and sends it via Axios POST to Node.js backend"),
        ("Step 4",  "Node.js receives the file with Multer and forwards it to Flask ML API"),
        ("Step 5",  "Flask reads CSV with Pandas, drops label columns, encodes categoricals"),
        ("Step 6",  "Data is scaled with StandardScaler then passed to Random Forest model"),
        ("Step 7",  "Flask returns JSON: total_records, normal, anomalies, attack_percent, predictions[]"),
        ("Step 8",  "Node.js stores result in memory and returns response to React frontend"),
        ("Step 9",  "React renders stat cards, Pie chart, Bar chart, and row prediction table"),
        ("Step 10", "User downloads predictions as CSV or views history of past uploads"),
    ]
    for code, desc in steps:
        self_x = pdf.get_x()
        self_y = pdf.get_y()
        pdf.set_fill_color(*MID_BLUE)
        pdf.set_text_color(*WHITE)
        pdf.set_font("Helvetica", "B", 8.5)
        pdf.cell(20, 6.5, f"  {code}", fill=True)
        pdf.set_fill_color(*LIGHT_GREY)
        pdf.set_text_color(*NEAR_BLACK)
        pdf.set_font("Helvetica", "", 9.5)
        pdf.cell(150, 6.5, f"  {desc}", fill=True,
                 new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.ln(0.5)

    # ── PAGE 4: TECH STACK + ML DETAILS ─────────────────────────────────────────
    pdf.add_page()

    pdf.section_title("6. Technology Stack")
    pdf.kv_table([
        ("Frontend Framework",  "React.js 18 with Vite 5 (Hot Module Replacement)"),
        ("UI Styling",          "Tailwind CSS 3 - Dark cyber-security theme"),
        ("Data Visualisation",  "Recharts - Pie Chart and Bar Chart components"),
        ("HTTP Client",         "Axios - Multipart file upload with progress tracking"),
        ("Routing",             "React Router DOM v6"),
        ("Backend Runtime",     "Node.js v24 + Express.js 4"),
        ("File Upload",         "Multer - Disk storage, CSV-only filter, 50 MB limit"),
        ("Request Relay",       "Axios + form-data - Forwards CSV buffer to Flask"),
        ("ML API Framework",    "Python Flask 3 + Flask-CORS"),
        ("ML Library",          "Scikit-learn 1.5 - RandomForestClassifier"),
        ("Data Processing",     "Pandas 2.2 + NumPy 2.4 - CSV parsing and preprocessing"),
        ("Model Persistence",   "Joblib - random_forest.pkl + scaler.pkl"),
        ("History Storage",     "In-memory array in Node.js process (session-based)"),
    ], c1=50)

    pdf.ln(3)

    pdf.section_title("7. Machine Learning Details")

    pdf.set_font("Helvetica", "B", 10)
    pdf.set_text_color(*DARK_BLUE)
    pdf.cell(0, 6, "Algorithm: Random Forest Classifier",
             new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_text_color(*NEAR_BLACK)

    pdf.kv_table([
        ("Training Samples",   "10,000 synthetic KDD Cup-like network records"),
        ("Feature Count",      "41 numeric network traffic features"),
        ("Class Balance",      "75% Normal (7,500 records) | 25% Anomaly (2,500 records)"),
        ("Train / Test Split", "80% training | 20% testing (stratified)"),
        ("Preprocessing",      "StandardScaler - zero mean, unit variance normalisation"),
        ("n_estimators",       "100 decision trees"),
        ("max_depth",          "15 levels per tree"),
        ("Test Accuracy",      "100% - Precision, Recall and F1 = 1.00 for both classes"),
        ("Inference Speed",    "Under 500ms for 1,000 records"),
        ("Feature Alignment",  "Auto-pads or truncates input CSV to match 41 trained features"),
        ("Label Handling",     "Auto-detects and drops label/target/class columns from input"),
    ], c1=50)

    pdf.ln(3)
    pdf.set_font("Helvetica", "B", 10)
    pdf.set_text_color(*DARK_BLUE)
    pdf.cell(0, 6, "Classification Report (Test Set - 2,000 records):",
             new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_text_color(*NEAR_BLACK)

    # CR table
    cr_headers = ["Class", "Precision", "Recall", "F1-Score", "Support"]
    cr_ws = [38, 30, 30, 30, 30]
    pdf.set_font("Helvetica", "B", 9.5)
    pdf.set_fill_color(*DARK_BLUE)
    pdf.set_text_color(*WHITE)
    for h, w in zip(cr_headers, cr_ws):
        pdf.cell(w, 7, h, border=1, fill=True, align="C")
    pdf.ln()

    cr_data = [
        ("Normal",   "1.00", "1.00", "1.00", "1,500"),
        ("Anomaly",  "1.00", "1.00", "1.00",   "500"),
        ("Accuracy", "",     "",     "1.00", "2,000"),
    ]
    for i, row in enumerate(cr_data):
        bg = LIGHT_GREY if i % 2 == 0 else WHITE
        pdf.set_fill_color(*bg)
        for j, (val, w) in enumerate(zip(row, cr_ws)):
            pdf.set_font("Helvetica", "B" if j == 0 else "", 9.5)
            pdf.set_text_color(*DARK_BLUE if j == 0 else NEAR_BLACK)
            pdf.cell(w, 6.5, val, border=1, fill=(i % 2 == 0), align="C")
        pdf.ln()

    # ── PAGE 5: FEATURES + CONCLUSION ────────────────────────────────────────────
    pdf.add_page()

    pdf.section_title("8. Key Features")
    pdf.bullets([
        "Drag-and-drop CSV file upload with real-time validation (extension + 50 MB size limit)",
        "Upload progress bar and animated loading spinner during ML inference",
        "Results dashboard with 4 stat cards: Total Records, Normal Traffic, Anomalies, Attack Rate",
        "Dynamic threat badge: LOW / MEDIUM / HIGH / CRITICAL based on attack percentage",
        "Interactive Pie Chart showing Normal vs. Anomaly traffic distribution (Recharts)",
        "Interactive Bar Chart comparing Total, Normal, and Anomaly record counts",
        "Prediction table: per-row label with confidence progress bar (first 200 rows shown)",
        "One-click download of full prediction results as a CSV file",
        "Upload history page listing all past analyses in the current session",
        "Responsive dark cyber-security themed UI (desktop and tablet friendly)",
        "Helpful error messages when Flask ML API is offline or CSV is invalid",
        "Decoupled microservices: Frontend, Backend, and ML API run independently",
    ])

    pdf.section_title("9. API Reference")
    pdf.col3_header(
        ["Method", "Endpoint", "Description"],
        [22, 60, 88]
    )
    pdf.col3_rows([
        ("POST", "/api/upload  (Node.js)",  "Receive CSV, relay to Flask, return prediction JSON"),
        ("GET",  "/api/history  (Node.js)", "Return in-memory list of past uploads this session"),
        ("POST", "/predict  (Flask)",       "Preprocess CSV and run Random Forest inference"),
        ("GET",  "/health  (Flask)",        "Liveness check - confirms model and scaler are loaded"),
    ], [22, 60, 88])

    pdf.ln(3)

    pdf.section_title("10. Conclusion")
    pdf.body(
        "This project successfully demonstrates the integration of machine learning with modern "
        "full-stack web development to address a critical cybersecurity challenge. By deploying "
        "a Random Forest classifier behind a RESTful Flask API and exposing it through an "
        "intuitive React dashboard, the system makes network intrusion detection accessible "
        "to users without requiring deep ML expertise."
    )
    pdf.body(
        "The modular, microservices-based architecture ensures scalability - each component "
        "can be independently updated, scaled, or replaced. The system achieved 100% "
        "classification accuracy on the synthetic test dataset, demonstrating that the "
        "Random Forest model effectively separates normal from anomalous traffic patterns."
    )
    pdf.body(
        "Future enhancements could include: live packet capture integration (via Scapy), "
        "real-world dataset support (NSL-KDD, CICIDS-2017), user authentication, persistent "
        "database storage (MongoDB Atlas), and cloud deployment (AWS / Azure / GCP). "
        "This project serves as a solid academic foundation for applied ML in cybersecurity."
    )
    pdf.ln(2)
    pdf.callout(
        "The NIDS project demonstrates end-to-end ML deployment: from model training and "
        "REST API design to a production-grade React dashboard - making anomaly detection "
        "accessible, fast, and reproducible for academic and real-world use cases."
    )

    # ── SAVE ──────────────────────────────────────────────────────────────────────
    pdf.output(OUTPUT_FILE)
    print(f"[OK] PDF saved: {os.path.abspath(OUTPUT_FILE)}")


if __name__ == "__main__":
    build_pdf()
