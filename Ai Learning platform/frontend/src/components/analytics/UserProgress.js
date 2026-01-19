import React from "react";

const UserProgress = ({ data }) => {
  if (!data || data.length === 0) {
    return <div>No progress data available.</div>;
  }

  const totalAttempts = data.reduce((sum, day) => sum + day.attempts, 0);
  const averageAccuracy =
    data.reduce((sum, day) => sum + day.accuracy, 0) / data.length;
  const bestDay = data.reduce(
    (best, day) => (day.accuracy > best.accuracy ? day : best),
    data[0]
  );
  const improvement =
    data.length > 1 ? data[data.length - 1].accuracy - data[0].accuracy : 0;

  return (
    <div className="user-progress">
      <div className="progress-stats">
        <div className="stat-item">
          <div className="stat-value">{totalAttempts}</div>
          <div className="stat-label">Total Attempts</div>
        </div>
        <div className="stat-item">
          <div className="stat-value">{averageAccuracy.toFixed(1)}%</div>
          <div className="stat-label">Average Accuracy</div>
        </div>
        <div className="stat-item">
          <div className="stat-value">{bestDay.accuracy.toFixed(1)}%</div>
          <div className="stat-label">Best Performance</div>
        </div>
        <div className="stat-item">
          <div className="stat-value">{improvement.toFixed(1)}%</div>
          <div className="stat-label">Improvement</div>
        </div>
      </div>

      <div className="progress-insights">
        <h4>Learning Insights</h4>
        <ul>
          <li>
            You've been consistently practicing with an average of{" "}
            {(totalAttempts / data.length).toFixed(1)} attempts per day.
          </li>
          <li>
            Your best performance was on{" "}
            {new Date(bestDay.date).toLocaleDateString()}.
          </li>
          <li>
            {improvement > 0
              ? `Great job! You've improved by ${improvement.toFixed(1)}%.`
              : "Keep practicing to see improvement!"}
          </li>
        </ul>
      </div>
    </div>
  );
};

export default UserProgress;
