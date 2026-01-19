import React, { useState, useEffect } from "react";
import { getPerformanceTrends, getQuestionAnalysis } from "../services/api";
import PerformanceChart from "../components/analytics/PerformanceChart";
import AccuracyTrends from "../components/analytics/AccuracyTrends";
import UserProgress from "../components/analytics/UserProgress";

const Analytics = () => {
  const [performanceData, setPerformanceData] = useState([]);
  const [questionAnalysis, setQuestionAnalysis] = useState([]);
  const [timeRange, setTimeRange] = useState(30);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    fetchAnalyticsData();
  }, [timeRange]);

  const fetchAnalyticsData = async () => {
    try {
      setLoading(true);
      setError("");
      const [trendsResponse, analysisResponse] = await Promise.all([
        getPerformanceTrends(timeRange),
        getQuestionAnalysis(),
      ]);

      setPerformanceData(trendsResponse.data.trends);
      setQuestionAnalysis(analysisResponse.data.question_analysis);
    } catch (error) {
      console.error("Error fetching analytics data:", error);
      setError("Failed to load analytics data. Please try again.");
    } finally {
      setLoading(false);
    }
  };

  const handleTimeRangeChange = (range) => {
    setTimeRange(range);
  };

  if (loading && performanceData.length === 0) {
    return (
      <div className="analytics-page">
        <div className="loading">Loading analytics...</div>
      </div>
    );
  }

  return (
    <div className="analytics-page">
      <div className="analytics-header">
        <h1>Detailed Analytics</h1>
        <div className="time-range-selector">
          <button
            className={timeRange === 7 ? "active" : ""}
            onClick={() => handleTimeRangeChange(7)}
          >
            7 Days
          </button>
          <button
            className={timeRange === 30 ? "active" : ""}
            onClick={() => handleTimeRangeChange(30)}
          >
            30 Days
          </button>
          <button
            className={timeRange === 90 ? "active" : ""}
            onClick={() => handleTimeRangeChange(90)}
          >
            90 Days
          </button>
        </div>
      </div>

      {error && <div className="error-message">{error}</div>}

      <div className="analytics-content">
        <div className="chart-container card">
          <h2>Accuracy Trends ({timeRange} Days)</h2>
          {performanceData.length > 0 ? (
            <PerformanceChart data={performanceData} height={400} />
          ) : (
            <div className="no-data">
              <p>No performance data available for the selected period.</p>
            </div>
          )}
        </div>

        <div className="analysis-grid">
          <div className="analysis-section card">
            <h2>Question Difficulty Analysis</h2>
            <AccuracyTrends data={questionAnalysis} />
          </div>

          <div className="analysis-section card">
            <h2>Learning Progress</h2>
            <UserProgress data={performanceData} />
          </div>
        </div>

        <div className="detailed-analysis card">
          <h2>Question Performance Details</h2>
          {questionAnalysis.length > 0 ? (
            <div className="questions-table">
              <table>
                <thead>
                  <tr>
                    <th>Question</th>
                    <th>Difficulty</th>
                    <th>Accuracy</th>
                    <th>Attempts</th>
                  </tr>
                </thead>
                <tbody>
                  {questionAnalysis.map((question, index) => (
                    <tr key={index}>
                      <td className="question-content">
                        {question.question_content}
                      </td>
                      <td>
                        <span
                          className={`difficulty-badge ${question.difficulty.toLowerCase()}`}
                        >
                          {question.difficulty}
                        </span>
                      </td>
                      <td>
                        <div className="accuracy-bar">
                          <div
                            className="accuracy-fill"
                            style={{ width: `${question.average_accuracy}%` }}
                          ></div>
                          <span>{question.average_accuracy.toFixed(1)}%</span>
                        </div>
                      </td>
                      <td>{question.attempts}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          ) : (
            <div className="no-data">
              <p>No question analysis data available.</p>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default Analytics;
