import React, { useState, useEffect } from "react";
import { getUserQuestions } from "../services/api";

const QuestionsBank = () => {
  const [questions, setQuestions] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [currentPage, setCurrentPage] = useState(1);
  const [totalPages, setTotalPages] = useState(1);

  useEffect(() => {
    fetchQuestions();
  }, [currentPage]);

  const fetchQuestions = async () => {
    try {
      setLoading(true);
      const response = await getUserQuestions(currentPage, 10);
      setQuestions(response.data.questions);
      setTotalPages(response.data.pages);
    } catch (error) {
      console.error("Error fetching questions:", error);
      setError("Failed to load questions.");
    } finally {
      setLoading(false);
    }
  };

  const handlePageChange = (newPage) => {
    setCurrentPage(newPage);
  };

  if (loading && questions.length === 0) {
    return (
      <div className="questions-bank">
        <div className="loading">Loading questions...</div>
      </div>
    );
  }

  return (
    <div className="questions-bank">
      <div className="page-header">
        <h1>Questions Bank</h1>
        <p>View all your asked questions and their history</p>
      </div>

      {error && <div className="error-message">{error}</div>}

      <div className="questions-stats">
        <div className="stat-card">
          <h3>Total Questions</h3>
          <div className="stat-number">{questions.length}</div>
        </div>
      </div>

      <div className="questions-list">
        <h2>Your Questions</h2>
        {questions.length === 0 ? (
          <div className="empty-state">
            <p>
              No questions found. Start by asking some questions in the Ask AI
              section!
            </p>
          </div>
        ) : (
          <>
            <div className="questions-table">
              <table>
                <thead>
                  <tr>
                    <th>Question</th>
                    <th>Type</th>
                    <th>Category</th>
                    <th>Evaluations</th>
                    <th>Created Date</th>
                  </tr>
                </thead>
                <tbody>
                  {questions.map((question) => (
                    <tr key={question.id}>
                      <td className="question-content">
                        {question.content.length > 100
                          ? question.content.substring(0, 100) + "..."
                          : question.content}
                      </td>
                      <td>
                        <span
                          className={`question-type ${question.question_type}`}
                        >
                          {question.question_type}
                        </span>
                      </td>
                      <td>{question.category || "General"}</td>
                      <td>{question.evaluation_count || 0}</td>
                      <td>
                        {new Date(question.created_at).toLocaleDateString()}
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

export default QuestionsBank;
