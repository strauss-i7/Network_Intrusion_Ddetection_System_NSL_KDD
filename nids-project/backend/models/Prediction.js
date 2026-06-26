// models/Prediction.js  —  Mongoose Schema
const mongoose = require("mongoose");

const PredictionSchema = new mongoose.Schema(
  {
    filename:     { type: String, required: true },
    uploadDate:   { type: Date,   default: Date.now },
    totalRecords: { type: Number, required: true },
    anomalies:    { type: Number, required: true },
    normal:       { type: Number, required: true },
    attackPercent:{ type: Number, required: true },
  },
  { timestamps: true }
);

module.exports = mongoose.model("Prediction", PredictionSchema);
