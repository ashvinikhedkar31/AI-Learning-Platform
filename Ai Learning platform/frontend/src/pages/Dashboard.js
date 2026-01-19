// src/pages/Dashboard.jsx
import React, { useState, useEffect } from "react";
import { getDashboardStats, getPerformanceTrends } from "../services/api";

// Try to import components — if they are undefined we'll render fallbacks
import StatsCard from "../components/dashboard/StatsCard";
import RecentActivity from "../components/dashboard/RecentActivity";
import PerformanceChart from "../components/analytics/PerformanceChart";

/* --- Simple inline fallback components (only used if real components are missing) --- */
const FallbackStatsCard = ({ title, value, icon, subtitle }) => (
  <div style={{ border: "1px solid #eee", padding: 12, borderRadius: 8 }}>
    <div style={{ fontSize: 14, color: "#666" }}>{title}</div>
    <div style={{ fontSize: 20, fontWeight: "600" }}>
      {icon} {value}
    </div>
    {subtitle && <div style={{ fontSize: 12, color: "#888" }}>{subtitle}</div>}
  </div>
);

const FallbackRecentActivity = ({ activities = [] }) => (
  <div>
    {activities.length === 0 ? (
      <div>No recent activity</div>
    ) : (
      activities.map((a, idx) => (
        <div
          key={idx}
          style={{
            marginBottom: 8,
            borderBottom: "1px solid #f0f0f0",
            paddingBottom: 8,
          }}
        >
          <div style={{ fontWeight: 600 }}>{a.title || a.action}</div>
          <div style={{ fontSize: 12, color: "#666" }}>
            {a.detail || a.timestamp}
          </div>
        </div>
      ))
    )}
  </div>
);

const FallbackPerformanceChart = ({ data = [], height = 200 }) => (
  <div
    style={{
      height,
      border: "1px dashed #ddd",
      display: "flex",
      alignItems: "center",
      justifyContent: "center",
    }}
  >
    <div style={{ color: "#777" }}>
      Chart placeholder — {data.length} points
    </div>
  </div>
);

const Dashboard = () => {
  const [stats, setStats] = useState(null);
  const [recentActivity, setRecentActivity] = useState([]);
  const [performanceTrends, setPerformanceTrends] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  // debug: see which imports are undefined
  useEffect(() => {
    // eslint-disable-next-line no-console
    console.log("Imported components:", {
      StatsCard: typeof StatsCard,
      RecentActivity: typeof RecentActivity,
      PerformanceChart: typeof PerformanceChart,
    });
  }, []);

  useEffect(() => {
    fetchDashboardData();
  }, []);

  const fetchDashboardData = async () => {
    try {
      setLoading(true);
      setError("");
      const [statsResponse, trendsResponse] = await Promise.all([
        getDashboardStats(),
        getPerformanceTrends(7),
      ]);

      setStats(statsResponse?.data?.stats || {});
      setRecentActivity(statsResponse?.data?.recent_activity || []);
      setPerformanceTrends(trendsResponse?.data?.trends || []);
    } catch (err) {
      // eslint-disable-next-line no-console
      console.error("Error fetching dashboard data:", err);
      setError("Failed to load dashboard data. Please try again.");
    } finally {
      setLoading(false);
    }
  };

  // choose actual components if available, otherwise use fallback
  const StatsCardComponent =
    typeof StatsCard === "function" ? StatsCard : FallbackStatsCard;
  const RecentActivityComponent =
    typeof RecentActivity === "function"
      ? RecentActivity
      : FallbackRecentActivity;
  const PerformanceChartComponent =
    typeof PerformanceChart === "function"
      ? PerformanceChart
      : FallbackPerformanceChart;

  if (loading) {
    return (
      <div className="dashboard">
        <div className="loading">Loading dashboard...</div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="dashboard">
        <div className="error-message">{error}</div>
        <button onClick={fetchDashboardData} className="btn btn-primary">
          Retry
        </button>
      </div>
    );
  }

  return (
    <div className="dashboard">
      <div className="dashboard-header">
        <h1>Learning Analytics Dashboard</h1>
        <p>Track your progress and performance</p>
      </div>

      {stats && (
        <div className="stats-grid">
          <StatsCardComponent
            title="Total Questions"
            value={stats.total_questions || 0}
            icon="📝"
            color="blue"
          />
          <StatsCardComponent
            title="Evaluations"
            value={stats.total_evaluations || 0}
            icon="📊"
            color="green"
          />
          <StatsCardComponent
            title="PDF Documents"
            value={stats.total_pdfs || 0}
            icon="📚"
            color="purple"
          />
          <StatsCardComponent
            title="Overall Accuracy"
            value={`${stats.overall_accuracy ?? 0}%`}
            icon="🎯"
            color="orange"
            subtitle={`${stats.correct_answers ?? 0}/${
              stats.total_attempts ?? 0
            } correct`}
          />
        </div>
      )}

      <div className="content-row" style={{ display: "flex", gap: 20 }}>
        <div className="chart-section" style={{ flex: 2 }}>
          <h2>Performance Trends (Last 7 Days)</h2>
          <PerformanceChartComponent data={performanceTrends} height={300} />
        </div>

        <div className="activity-section" style={{ width: 360 }}>
          <h2>Recent Activity</h2>
          <RecentActivityComponent activities={recentActivity} />
        </div>
      </div>
    </div>
  );
};

export default Dashboard;
