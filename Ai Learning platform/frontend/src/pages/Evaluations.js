import React, { useState, useEffect } from "react";
import { getUserEvaluations } from "../services/api";

const Evaluations = () => {
  const [evaluations, setEvaluations] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [currentPage, setCurrentPage] = useState(1);
  const [totalPages, setTotalPages] = useState(1);

  useEffect(() => {
    fetchEvaluations();
  }, [currentPage]);

  const fetchEvaluations = async () => {
    try {
      setLoading(true);
      const response = await getUserEvaluations(currentPage, 10);
      setEvaluations(response.data.evaluations);
      setTotalPages(response.data.pages);
    } catch (error) {
      console.error("Error fetching evaluations:", error);
      setError("Failed to load evaluations.");
    } finally {
      setLoading(false);
    }
  };

  const handlePageChange = (newPage) => {
    setCurrentPage(newPage);
  };

  const getAccuracyColor = (accuracy) => {
    if (accuracy >= 80) return "high";
    if (accuracy >= 60) return "medium";
    return "low";
  };

  if (loading && evaluations.length === 0) {
    return (
      <div className="evaluations-page">
        <div className="loading">Loading evaluations...</div>
      </div>
    );
  }

  return (
    <div className="evaluations-page">
      <div className="page-header">
        <h1>Evaluation History</h1>
        <p>Review your answer evaluations and feedback</p>
      </div>

      {error && <div className="error-message">{error}</div>}

      <div className="evaluations-stats">
        <div className="stat-card">
          <h3>Total Evaluations</h3>
          <div className="stat-number">{evaluations.length}</div>
        </div>
        <div className="stat-card">
          <h3>Average Accuracy</h3>
          <div className="stat-number">
            {evaluations.length > 0
              ? (
                  evaluations.reduce(
                    (sum, evalItem) => sum + evalItem.accuracy_percentage,
                    0
                  ) / evaluations.length
                ).toFixed(1) + "%"
              : "0%"}
          </div>
        </div>
      </div>

      <div className="evaluations-list">
        <h2>Your Evaluations</h2>
        {evaluations.length === 0 ? (
          <div className="empty-state">
            <p>
              No evaluations found. Start by asking questions and evaluating
              your answers!
            </p>
          </div>
        ) : (
          <>
            <div className="evaluations-table">
              <table>
                <thead>
                  <tr>
                    <th>Question</th>
                    <th>Your Answer</th>
                    <th>Accuracy</th>
                    <th>Status</th>
                    <th>Feedback</th>
                    <th>Date</th>
                  </tr>
                </thead>
                <tbody>
                  {evaluations.map((evaluation) => (
                    <tr key={evaluation.id}>
                      <td className="question-content">
                        {evaluation.question_content?.length > 50
                          ? evaluation.question_content.substring(0, 50) + "..."
                          : evaluation.question_content || "N/A"}
                      </td>
                      <td className="user-answer">
                        {evaluation.user_answer.length > 50
                          ? evaluation.user_answer.substring(0, 50) + "..."
                          : evaluation.user_answer}
                      </td>
                      <td>
                        <div
                          className={`accuracy-score ${getAccuracyColor(
                            evaluation.accuracy_percentage
                          )}`}
                        >
                          {evaluation.accuracy_percentage?.toFixed(1)}%
                        </div>
                      </td>
                      <td>
                        <span
                          className={`status ${
                            evaluation.is_correct ? "correct" : "incorrect"
                          }`}
                        >
                          {evaluation.is_correct
                            ? "Correct"
                            : "Needs Improvement"}
                        </span>
                      </td>
                      <td className="feedback">
                        {evaluation.feedback?.length > 60
                          ? evaluation.feedback.substring(0, 60) + "..."
                          : evaluation.feedback}
                      </td>
                      <td>
                        {new Date(evaluation.evaluated_at).toLocaleDateString()}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>

            {totalPages > 1 && (
              <div className="pagination">
                <button
                  onClick={() => handlePageChange(currentPage - 1)}
                  disabled={currentPage === 1}
                  className="btn btn-secondary"
                >
                  Previous
                </button>
                <span className="page-info">
                  Page {currentPage} of {totalPages}
                </span>
                <button
                  onClick={() => handlePageChange(currentPage + 1)}
                  disabled={currentPage === totalPages}
                  className="btn btn-secondary"
                >
                  Next
                </button>
              </div>
            )}
          </>
        )}
      </div>
    </div>
  );
};

export default Evaluations;
