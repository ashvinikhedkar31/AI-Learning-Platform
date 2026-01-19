-- AI Learning Platform Database Schema
-- This schema supports user management, question answering, PDF processing, and analytics

-- Users table
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username VARCHAR(64) UNIQUE NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    password_hash VARCHAR(128) NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- PDF Documents table
CREATE TABLE IF NOT EXISTS pdf_documents (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    filename VARCHAR(255) NOT NULL,
    content TEXT,
    extracted_questions TEXT,
    upload_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    user_id INTEGER NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
);

-- Questions table
CREATE TABLE IF NOT EXISTS questions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    content TEXT NOT NULL,
    question_type VARCHAR(50) DEFAULT 'general',
    category VARCHAR(100),
    source_pdf_id INTEGER,
    user_id INTEGER NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE,
    FOREIGN KEY (source_pdf_id) REFERENCES pdf_documents (id) ON DELETE SET NULL
);

-- Evaluations table
CREATE TABLE IF NOT EXISTS evaluations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_answer TEXT NOT NULL,
    ai_answer TEXT NOT NULL,
    similarity_score FLOAT,
    accuracy_percentage FLOAT,
    feedback TEXT,
    improvements TEXT,
    is_correct BOOLEAN,
    evaluated_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    question_id INTEGER NOT NULL,
    user_id INTEGER NOT NULL,
    FOREIGN KEY (question_id) REFERENCES questions (id) ON DELETE CASCADE,
    FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
);

-- User Sessions table (for extended features)
CREATE TABLE IF NOT EXISTS user_sessions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    session_token VARCHAR(255) UNIQUE NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    expires_at DATETIME NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
);

-- Analytics table (for storing aggregated data)
CREATE TABLE IF NOT EXISTS analytics (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    metric_name VARCHAR(100) NOT NULL,
    metric_value FLOAT NOT NULL,
    recorded_date DATE NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
);

-- Indexes for better performance
CREATE INDEX IF NOT EXISTS idx_users_email ON users(email);
CREATE INDEX IF NOT EXISTS idx_users_username ON users(username);
CREATE INDEX IF NOT EXISTS idx_questions_user_id ON questions(user_id);
CREATE INDEX IF NOT EXISTS idx_questions_created_at ON questions(created_at);
CREATE INDEX IF NOT EXISTS idx_evaluations_user_id ON evaluations(user_id);
CREATE INDEX IF NOT EXISTS idx_evaluations_question_id ON evaluations(question_id);
CREATE INDEX IF NOT EXISTS idx_evaluations_evaluated_at ON evaluations(evaluated_at);
CREATE INDEX IF NOT EXISTS idx_pdf_documents_user_id ON pdf_documents(user_id);
CREATE INDEX IF NOT EXISTS idx_analytics_user_date ON analytics(user_id, recorded_date);

-- Triggers for updated_at timestamps
CREATE TRIGGER IF NOT EXISTS update_users_timestamp 
AFTER UPDATE ON users
BEGIN
    UPDATE users SET updated_at = CURRENT_TIMESTAMP WHERE id = NEW.id;
END;

-- Insert sample data for testing
INSERT OR IGNORE INTO users (username, email, password_hash) VALUES 
('demo', 'demo@example.com', 'pbkdf2:sha256:260000$abc123$def456ghi789'),
('testuser', 'test@example.com', 'pbkdf2:sha256:260000$xyz789$123456abc789');

-- Sample questions
INSERT OR IGNORE INTO questions (content, question_type, category, user_id) VALUES 
('What is the capital of France?', 'general', 'Geography', 1),
('Explain the process of photosynthesis', 'general', 'Biology', 1),
('What are the main principles of machine learning?', 'general', 'Computer Science', 2);

-- Sample evaluations
INSERT OR IGNORE INTO evaluations (
    user_answer, ai_answer, similarity_score, accuracy_percentage, 
    feedback, improvements, is_correct, question_id, user_id
) VALUES 
('Paris', 'The capital of France is Paris', 95.5, 95.5, 'Excellent answer!', 'None needed', 1, 1, 1),
('London', 'The capital of France is Paris', 25.0, 25.0, 'Incorrect answer', 'Review European capitals', 0, 1, 2);

-- Print confirmation
SELECT 'Database schema created successfully' as status;