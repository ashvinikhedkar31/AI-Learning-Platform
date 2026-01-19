import React from "react";

const RecentActivity = ({ activities = [] }) => {
  if (activities.length === 0) {
    return <p>No recent activity.</p>;
  }

  return (
    <ul className="recent-activity">
      {activities.map((item, index) => (
        <li key={index}>
          <strong>{item.type}</strong> – {item.description}
          <span className="activity-date">
            {new Date(item.date).toLocaleString()}
          </span>
        </li>
      ))}
    </ul>
  );
};

export default RecentActivity;
