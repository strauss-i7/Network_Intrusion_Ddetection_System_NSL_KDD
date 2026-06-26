// src/services/api.js
import axios from "axios";

const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL || "http://localhost:5000",
  timeout: 120_000,
});

/**
 * Upload a CSV file for NIDS prediction.
 * @param {File} file
 * @param {Function} onUploadProgress
 */
export const uploadCSV = (file, onUploadProgress) => {
  const formData = new FormData();
  formData.append("file", file);
  return api.post("/api/upload", formData, {
    headers: { "Content-Type": "multipart/form-data" },
    onUploadProgress,
  });
};

/**
 * Fetch prediction history from MongoDB.
 */
export const fetchHistory = () => api.get("/api/history");

export default api;
