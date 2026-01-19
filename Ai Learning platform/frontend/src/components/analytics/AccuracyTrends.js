import React from "react";

const AccuracyTrends = ({ data }) => {
  if (!data || data.length === 0) {
    return <div>No performance data available for the selected period.</div>;
  }

  // Calculate average accuracy
  const avgAccuracy =
    data.reduce((sum, item) => sum + item.score, 0) / data.length;

  return (
    <div className="accuracy-trends">
      <h4>Accuracy Trends</h4>

      {/* Average Accuracy */}
      <div className="average-accuracy">
        <h5>Overall Average Accuracy</h5>
        <div className="avg-score">{avgAccuracy.toFixed(1)}%</div>
      </div>

      {/* Trend List */}
      <div className="trend-list">
        <h5>Daily Performance</h5>
        <ul>
          {data.map((item, index) => (
            <li key={index}>
              <strong>{item.date}</strong> — {item.score.toFixed(1)}%
            </li>
          ))}
        </ul>
      </div>
    </div>
  );
};

export default AccuracyTrends;
