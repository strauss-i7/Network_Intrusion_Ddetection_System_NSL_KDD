// src/App.jsx
import { Routes, Route } from "react-router-dom";
import Navbar      from "./components/Navbar";
import UploadPage  from "./pages/UploadPage";
import ResultsPage from "./pages/ResultsPage";
import HistoryPage from "./pages/HistoryPage";

export default function App() {
  return (
    <div className="min-h-screen bg-cyber-black">
      <Navbar />
      <Routes>
        <Route path="/"        element={<UploadPage  />} />
        <Route path="/results" element={<ResultsPage />} />
        <Route path="/history" element={<HistoryPage />} />
        {/* 404 fallback */}
        <Route
          path="*"
          element={
            <div className="flex flex-col items-center justify-center min-h-[70vh] gap-4">
              <div className="text-7xl">🔍</div>
              <h2 className="text-2xl font-bold text-cyber-text">Page Not Found</h2>
              <p className="text-cyber-muted">The route you visited does not exist.</p>
              <a href="/" className="cyber-btn-primary mt-4">← Go Home</a>
            </div>
          }
        />
      </Routes>
    </div>
  );
}
