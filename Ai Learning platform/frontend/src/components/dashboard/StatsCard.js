import React from "react";

const StatsCard = ({ title, value, icon, color, subtitle }) => {
  return (
    <div className="stats-card" style={{ borderLeft: `5px solid ${color}` }}>
      <div className="stats-icon">{icon}</div>
      <div className="stats-content">
        <h3>{title}</h3>
        <h2>{value}</h2>
        {subtitle && <p className="stats-subtitle">{subtitle}</p>}
      </div>
    </div>
  );
};

export default StatsCard;
