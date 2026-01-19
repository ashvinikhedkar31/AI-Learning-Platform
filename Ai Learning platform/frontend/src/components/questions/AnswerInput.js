import React from "react";

const AnswerInput = ({ userAnswer, setUserAnswer, onEvaluate, loading }) => {
  const handleSubmit = (e) => {
    e.preventDefault();
    if (userAnswer.trim()) {
      onEvaluate();
    }
  };

  return (
    <div className="card">
      <div className="card-header">
        <h2>Your Answer</h2>
      </div>
      <form onSubmit={handleSubmit}>
        <div className="form-group">
          <label htmlFor="userAnswer">Write Your Answer</label>
          <textarea
            id="userAnswer"
            className="form-control"
            value={userAnswer}
            onChange={(e) => setUserAnswer(e.target.value)}
            placeholder="Write your answer here for AI evaluation..."
            rows="6"
            disabled={loading}
          />
        </div>
        <button
          type="submit"
          className="btn btn-success"
          disabled={!userAnswer.trim() || loading}
        >
          {loading ? "Evaluating..." : "Evaluate Answer"}
        </button>
      </form>
    </div>
  );
};

export default AnswerInput;
