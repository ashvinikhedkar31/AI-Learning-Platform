import React from "react";

const AIResponse = ({ response }) => {
  if (!response) return null;

  return (
    <div className="card">
      <div className="card-header">
        <h2>AI Response</h2>
      </div>
      <div className="ai-answer">
        <p>
          <strong>AI's Answer:</strong>
        </p>
        <div className="answer-content">{response.ai_answer}</div>
        {response.question_id && (
          <div className="answer-meta">
            <small>Question ID: {response.question_id}</small>
          </div>
        )}
      </div>
    </div>
  );
};

export default AIResponse;
