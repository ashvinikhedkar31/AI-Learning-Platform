import axios from "axios";

// ====================== BASE URL ==========================
const API_BASE_URL = "http://localhost:5000/api";

// Create axios instance
const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    "Content-Type": "application/json",
  },
});

// ====================== TOKEN HANDLER ==========================
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem("token");
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => Promise.reject(error)
);

// ====================== ERROR HANDLER ==========================
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem("token");
      window.location.href = "/login";
    }
    return Promise.reject(error);
  }
);

// =============================================================
// ======================= AUTH API ============================
// =============================================================
export const loginUser = (email, password) =>
  api.post("/auth/login", { email, password });

export const registerUser = (username, email, password) =>
  api.post("/auth/register", { username, email, password });

export const getCurrentUser = () => api.get("/auth/me");

// =============================================================
// ======================= QUESTIONS API ========================
// =============================================================
export const askQuestion = (data) => api.post("/questions/ask", data);

export const getUserQuestions = (page = 1, perPage = 10) =>
  api.get(`/questions?page=${page}&per_page=${perPage}`);

export const getQuestion = (questionId) => api.get(`/questions/${questionId}`);

// =============================================================
// ======================= EVALUATIONS API ======================
// =============================================================
export const evaluateAnswer = (data) => api.post("/evaluations/evaluate", data);

export const getUserEvaluations = (page = 1, perPage = 10) =>
  api.get(`/evaluations?page=${page}&per_page=${perPage}`);

export const getEvaluation = (evaluationId) =>
  api.get(`/evaluations/${evaluationId}`);

// =============================================================
// ======================= PDF UPLOAD API =======================
// =============================================================
export const uploadPDF = (formData) =>
  api.post("/pdf/upload", formData, {
    headers: { "Content-Type": "multipart/form-data" },
  });

export const getUserPDFs = () => api.get("/pdf");

export const getPDFQuestions = (pdfId) => api.get(`/pdf/${pdfId}/questions`);

export const deletePDF = (pdfId) => api.delete(`/pdf/${pdfId}`);

// =============================================================
// ======================= ANALYTICS API ========================
// =============================================================
export const getDashboardStats = () => api.get("/analytics/dashboard");

export const getPerformanceTrends = (days = 30) =>
  api.get(`/analytics/performance-trends?days=${days}`);

export const getQuestionAnalysis = () =>
  api.get("/analytics/question-analysis");

// Export api instance
export default api;
