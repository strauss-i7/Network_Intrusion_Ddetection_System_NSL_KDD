// middleware/errorHandler.js
// eslint-disable-next-line no-unused-vars
module.exports = (err, _req, res, _next) => {
  console.error("[ERROR]", err.message);
  res.status(err.status || 500).json({
    error: err.message || "Internal Server Error",
  });
};
