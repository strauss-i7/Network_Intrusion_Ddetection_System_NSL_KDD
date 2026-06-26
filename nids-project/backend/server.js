// server.js  —  NIDS Express Backend (no MongoDB)
require("dotenv").config();
const express      = require("express");
const cors         = require("cors");
const uploadRoutes = require("./routes/upload");
const errorHandler = require("./middleware/errorHandler");

const app  = express();
const PORT = process.env.PORT || 5000;

app.use(cors({ origin: "*" }));
app.use(express.json());
app.use(express.urlencoded({ extended: true }));

app.use("/api", uploadRoutes);
app.get("/", (_req, res) => res.json({ message: "NIDS Backend API is running." }));
app.use(errorHandler);

app.listen(PORT, () =>
  console.log(`[OK] Backend running on http://localhost:${PORT}`)
);
