// Validation utility functions

export const validation = {
  // Required field validation
  required: (value) => {
    if (!value || value.toString().trim() === "") {
      return "This field is required";
    }
    return null;
  },

  // Email validation
  email: (value) => {
    if (!value) return null;

    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    if (!emailRegex.test(value)) {
      return "Please enter a valid email address";
    }
    return null;
  },

  // Minimum length validation
  minLength: (value, min) => {
    if (!value) return null;

    if (value.length < min) {
      return `Must be at least ${min} characters long`;
    }
    return null;
  },

  // Maximum length validation
  maxLength: (value, max) => {
    if (!value) return null;

    if (value.length > max) {
      return `Must be no more than ${max} characters long`;
    }
    return null;
  },

  // Password validation
  password: (value) => {
    if (!value) return "Password is required";

    const errors = [];

    if (value.length < 6) {
      errors.push("at least 6 characters");
    }

    if (!/(?=.*[a-z])/.test(value)) {
      errors.push("one lowercase letter");
    }

    if (!/(?=.*[A-Z])/.test(value)) {
      errors.push("one uppercase letter");
    }

    if (!/(?=.*\d)/.test(value)) {
      errors.push("one number");
    }

    if (errors.length > 0) {
      return `Password must contain ${errors.join(", ")}`;
    }

    return null;
  },

  // Confirm password validation
  confirmPassword: (value, password) => {
    if (!value) return "Please confirm your password";

    if (value !== password) {
      return "Passwords do not match";
    }

    return null;
  },

  // File type validation
  fileType: (file, allowedTypes) => {
    if (!file) return null;

    const fileExtension = file.name.split(".").pop().toLowerCase();
    if (!allowedTypes.includes(`.${fileExtension}`)) {
      return `File type not supported. Allowed types: ${allowedTypes.join(
        ", "
      )}`;
    }

    return null;
  },

  // File size validation
  fileSize: (file, maxSize) => {
    if (!file) return null;

    if (file.size > maxSize) {
      return `File size must be less than ${maxSize / (1024 * 1024)}MB`;
    }

    return null;
  },

  // URL validation
  url: (value) => {
    if (!value) return null;

    try {
      new URL(value);
      return null;
    } catch {
      return "Please enter a valid URL";
    }
  },

  // Number validation
  number: (value) => {
    if (!value) return null;

    if (isNaN(value)) {
      return "Please enter a valid number";
    }

    return null;
  },

  // Range validation
  range: (value, min, max) => {
    if (!value) return null;

    const num = parseFloat(value);
    if (isNaN(num)) {
      return "Please enter a valid number";
    }

    if (num < min || num > max) {
      return `Must be between ${min} and ${max}`;
    }

    return null;
  },
};

// Form validation helper
export const validateForm = (formData, rules) => {
  const errors = {};

  Object.keys(rules).forEach((field) => {
    const value = formData[field];
    const fieldRules = rules[field];

    for (const rule of fieldRules) {
      const error = rule.validator(value, rule.params);
      if (error) {
        errors[field] = error;
        break;
      }
    }
  });

  return {
    isValid: Object.keys(errors).length === 0,
    errors,
  };
};

// Create validation rule
export const createRule = (validator, params = null) => ({
  validator,
  params,
});
