// routes/upload.js
const express    = require("express");
const multer     = require("multer");
const path       = require("path");
const fs         = require("fs");
const controller = require("../controllers/uploadController");

const router = express.Router();

// ── multer config ─────────────────────────────────────────────────────────────
const uploadDir = path.join(__dirname, "../uploads");
if (!fs.existsSync(uploadDir)) fs.mkdirSync(uploadDir, { recursive: true });

const storage = multer.diskStorage({
  destination: (_req, _file, cb) => cb(null, uploadDir),
  filename:    (_req,  file, cb) =>
    cb(null, `${Date.now()}-${file.originalname}`),
});

const fileFilter = (_req, file, cb) => {
  if (
    file.mimetype === "text/csv" ||
    file.originalname.toLowerCase().endsWith(".csv")
  ) {
    cb(null, true);
  } else {
    cb(new Error("Only CSV files are allowed."), false);
  }
};

const upload = multer({
  storage,
  fileFilter,
  limits: { fileSize: 50 * 1024 * 1024 },   // 50 MB max
});

// ── endpoints ─────────────────────────────────────────────────────────────────
router.post("/upload",  upload.single("file"), controller.uploadCSV);
router.get( "/history", controller.getHistory);

module.exports = router;
