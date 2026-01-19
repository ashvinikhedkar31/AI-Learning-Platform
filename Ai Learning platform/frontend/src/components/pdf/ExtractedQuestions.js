import React, { useState } from "react";

const ExtractedQuestions = ({ questions, pdfId }) => {
  const [activeTab, setActiveTab] = useState("general");

  if (!questions) {
    return <div>No questions extracted from this PDF.</div>;
  }

  const generalQuestions = questions.general_questions || [];
  const yearQuestions = questions.year_wise_questions || {};

  return (
    <div className="extracted-questions">
      <div className="questions-header">
        <h3>Extracted Questions</h3>
        <div className="tabs">
          <button
            className={`tab ${activeTab === "general" ? "active" : ""}`}
            onClick={() => setActiveTab("general")}
          >
            General Questions ({generalQuestions.length})
          </button>
          <button
            className={`tab ${activeTab === "yearly" ? "active" : ""}`}
            onClick={() => setActiveTab("yearly")}
          >
            Year-wise Questions ({Object.keys(yearQuestions).length} years)
          </button>
        </div>
      </div>

      <div className="questions-content">
        {activeTab === "general" && (
          <div className="questions-list">
            {generalQuestions.length > 0 ? (
              generalQuestions.map((question, index) => (
                <div key={index} className="question-item">
                  <span className="question-number">{index + 1}.</span>
                  <span className="question-text">{question}</span>
                </div>
              ))
            ) : (
              <p>No general questions found in this PDF.</p>
            )}
          </div>
        )}

        {activeTab === "yearly" && (
          <div className="year-questions">
            {Object.keys(yearQuestions).length > 0 ? (
              Object.entries(yearQuestions).map(([year, questions]) => (
                <div key={year} className="year-section">
                  <h4>Year {year}</h4>
                  <div className="questions-list">
                    {questions.map((question, index) => (
                      <div key={index} className="question-item">
                        <span className="question-number">{index + 1}.</span>
                        <span className="question-text">{question}</span>
                      </div>
                    ))}
                  </div>
                </div>
              ))
            ) : (
              <p>No year-wise questions found in this PDF.</p>
            )}
          </div>
        )}
      </div>
    </div>
  );
};

export default ExtractedQuestions;
