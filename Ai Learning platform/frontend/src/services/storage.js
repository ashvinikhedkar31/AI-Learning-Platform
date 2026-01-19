// Local storage utility functions

export const storage = {
  // Set item in localStorage
  set: (key, value) => {
    try {
      const serializedValue = JSON.stringify(value);
      localStorage.setItem(key, serializedValue);
    } catch (error) {
      console.error("Error saving to localStorage:", error);
    }
  },

  // Get item from localStorage
  get: (key, defaultValue = null) => {
    try {
      const item = localStorage.getItem(key);
      return item ? JSON.parse(item) : defaultValue;
    } catch (error) {
      console.error("Error reading from localStorage:", error);
      return defaultValue;
    }
  },

  // Remove item from localStorage
  remove: (key) => {
    try {
      localStorage.removeItem(key);
    } catch (error) {
      console.error("Error removing from localStorage:", error);
    }
  },

  // Clear all items from localStorage
  clear: () => {
    try {
      localStorage.clear();
    } catch (error) {
      console.error("Error clearing localStorage:", error);
    }
  },
};

// Specific storage keys
export const STORAGE_KEYS = {
  TOKEN: "token",
  USER: "user",
  SETTINGS: "app_settings",
  RECENT_QUESTIONS: "recent_questions",
};

// User preferences storage
export const userPreferences = {
  getTheme: () => storage.get("theme", "light"),
  setTheme: (theme) => storage.set("theme", theme),

  getLanguage: () => storage.get("language", "en"),
  setLanguage: (language) => storage.set("language", language),

  getNotifications: () => storage.get("notifications", true),
  setNotifications: (enabled) => storage.set("notifications", enabled),
};
