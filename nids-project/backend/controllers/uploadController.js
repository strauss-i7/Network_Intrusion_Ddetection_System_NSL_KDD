// controllers/uploadController.js  (no MongoDB — in-memory history)
const axios    = require("axios");
const FormData = require("form-data");
const fs       = require("fs");

const FLASK_API = process.env.FLASK_API_URL || "http://localhost:8000";

// Simple in-memory history array (lives as long as the server is running)
const history = [];

// ── POST /api/upload ──────────────────────────────────────────────────────────
exports.uploadCSV = async (req, res) => {
  if (!req.file) {
    return res.status(400).json({ error: "No CSV file uploaded." });
  }

  const filePath = req.file.path;
  const fileName = req.file.originalname;

  try {
    // Forward CSV to Flask ML API
    const form = new FormData();
    form.append("file", fs.createReadStream(filePath), {
      filename:    fileName,
      contentType: "text/csv",
    });

    const flaskRes = await axios.post(`${FLASK_API}/predict`, form, {
      headers:       form.getHeaders(),
      maxBodyLength: Infinity,
      timeout:       120_000,
    });

    const data = flaskRes.data;

    // Save to in-memory history
    history.unshift({
      _id:          Date.now().toString(),
      filename:     fileName,
      uploadDate:   new Date().toISOString(),
      totalRecords: data.total_records,
      anomalies:    data.anomalies,
      normal:       data.normal,
      attackPercent:data.attack_percent,
    });
    if (history.length > 50) history.pop(); // keep latest 50

    return res.json(data);
  } catch (err) {
    console.error("[ERR]", err.message);

    let msg = "An error occurred during analysis.";
    if (err.code === "ECONNREFUSED") {
      msg = "Flask ML API is not running. Start it with: python app.py (inside ml-api folder)";
    } else if (err.response?.data?.error) {
      msg = err.response.data.error;
    } else if (err.message) {
      msg = err.message;
    }

    return res.status(502).json({ error: msg });
  } finally {
    fs.unlink(filePath, () => {});
  }
};

// ── GET /api/history ──────────────────────────────────────────────────────────
exports.getHistory = (_req, res) => {
  return res.json(history);
};
