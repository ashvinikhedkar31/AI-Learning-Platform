import React from "react";

const QuestionInput = ({ question, setQuestion, onAsk, loading }) => {
  const handleSubmit = (e) => {
    e.preventDefault();
    if (question.trim()) {
      onAsk();
    }
  };

  return (
    <div className="card">
      <div className="card-header">
        <h2>Ask a Question</h2>
      </div>
      <form onSubmit={handleSubmit}>
        <div className="form-group">
          <label htmlFor="question">Your Question</label>
          <textarea
            id="question"
            className="form-control"
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            placeholder="Enter your question here... (e.g., What is the capital of France?)"
            rows="4"
            disabled={loading}
          />
        </div>
        <button
          type="submit"
          className="btn btn-primary"
          disabled={!question.trim() || loading}
        >
          {loading ? "Asking AI..." : "Ask AI"}
        </button>
      </form>
    </div>
  );
};

export default QuestionInput;
