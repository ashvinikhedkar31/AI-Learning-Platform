import React from "react";
import {
  BrowserRouter as Router,
  Routes,
  Route,
  Navigate,
  Outlet,
} from "react-router-dom";

import { AuthProvider } from "./contexts/AuthContext";

// 🔐 Protected wrapper
import ProtectedRoute from "./components/common/ProtectedRoute";

// Layout components
import Header from "./components/common/Header";
import Sidebar from "./components/common/Sidebar";

// ⭐ REAL PAGES (RESTORED)
import Dashboard from "./pages/Dashboard";
import AskAI from "./pages/AskAI";
import PDFManager from "./pages/PDFManager";
import QuestionsBank from "./pages/QuestionsBank";
import Evaluations from "./pages/Evaluations";
import Analytics from "./pages/Analytics";
import Profile from "./pages/Profile";

// Auth pages
import Login from "./components/auth/Login";
import Signup from "./components/auth/Signup";

import "./App.css";

function App() {
  return (
    <Router>
      <AuthProvider>
        <Routes>
          {/* Public Auth Routes */}
          <Route path="/login" element={<Login />} />
          <Route path="/signup" element={<Signup />} />

          {/* Protected Layout */}
          <Route
            path="/"
            element={
              <ProtectedRoute>
                <div className="app-layout">
                  <Header />
                  <div className="main-content">
                    <Sidebar />
                    <div className="content-area">
                      <Outlet />
                    </div>
                  </div>
                </div>
              </ProtectedRoute>
            }
          >
            {/* Protected Pages */}
            <Route index element={<Dashboard />} />
            <Route path="ask-ai" element={<AskAI />} />
            <Route path="pdf-manager" element={<PDFManager />} />
            <Route path="questions" element={<QuestionsBank />} />
            <Route path="evaluations" element={<Evaluations />} />
            <Route path="analytics" element={<Analytics />} />
            <Route path="profile" element={<Profile />} />
          </Route>

          {/* Catch-all */}
          <Route path="*" element={<Navigate to="/" replace />} />
        </Routes>
      </AuthProvider>
    </Router>
  );
}

export default App;
