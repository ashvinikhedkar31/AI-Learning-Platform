// Application constants

export const APP_CONFIG = {
  NAME: "AI Learning Platform",
  VERSION: "1.0.0",
  DESCRIPTION: "Intelligent Q&A and Evaluation System",
  API_BASE_URL: process.env.REACT_APP_API_URL || "http://localhost:5000/api",
  MAX_FILE_SIZE: 16 * 1024 * 1024, // 16MB
  SUPPORTED_FILE_TYPES: [".pdf"],
  PAGINATION: {
    DEFAULT_PAGE_SIZE: 10,
    MAX_PAGE_SIZE: 50,
  },
};

export const ROUTES = {
  HOME: "/",
  LOGIN: "/login",
  SIGNUP: "/signup",
  DASHBOARD: "/",
  ASK_AI: "/ask-ai",
  PDF_MANAGER: "/pdf-manager",
  QUESTIONS: "/questions",
  EVALUATIONS: "/evaluations",
  ANALYTICS: "/analytics",
  PROFILE: "/profile",
};

export const EVALUATION_THRESHOLDS = {
  EXCELLENT: 90,
  GOOD: 80,
  FAIR: 70,
  POOR: 60,
};

export const QUESTION_TYPES = {
  GENERAL: "general",
  PDF_BASED: "pdf_based",
  MULTIPLE_CHOICE: "multiple_choice",
  ESSAY: "essay",
};

export const DIFFICULTY_LEVELS = {
  EASY: "Easy",
  MEDIUM: "Medium",
  HARD: "Hard",
};

export const ERROR_MESSAGES = {
  NETWORK_ERROR: "Network error. Please check your connection.",
  UNAUTHORIZED: "Please log in to continue.",
  FORBIDDEN: "You do not have permission to perform this action.",
  NOT_FOUND: "The requested resource was not found.",
  SERVER_ERROR: "Server error. Please try again later.",
  VALIDATION_ERROR: "Please check your input and try again.",
  FILE_TOO_LARGE: "File size exceeds the maximum limit of 16MB.",
  UNSUPPORTED_FILE_TYPE: "Please upload a PDF file.",
};

export const SUCCESS_MESSAGES = {
  LOGIN_SUCCESS: "Login successful!",
  REGISTER_SUCCESS: "Registration successful!",
  PROFILE_UPDATE_SUCCESS: "Profile updated successfully!",
  PASSWORD_CHANGE_SUCCESS: "Password changed successfully!",
  PDF_UPLOAD_SUCCESS: "PDF uploaded and processed successfully!",
  QUESTION_ASKED_SUCCESS: "Question submitted successfully!",
  ANSWER_EVALUATED_SUCCESS: "Answer evaluated successfully!",
};
