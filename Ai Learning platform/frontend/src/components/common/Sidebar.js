import React from "react";
import { NavLink, useLocation } from "react-router-dom";

const Sidebar = () => {
  const location = useLocation();

  const menuItems = [
    { path: "/", icon: "📊", label: "Dashboard" },
    { path: "/ask-ai", icon: "🤖", label: "Ask AI" },
    { path: "/pdf-manager", icon: "📚", label: "PDF Manager" },
    { path: "/questions", icon: "❓", label: "Questions Bank" },
    { path: "/evaluations", icon: "📝", label: "Evaluations" },
    { path: "/analytics", icon: "📈", label: "Analytics" },
    { path: "/profile", icon: "👤", label: "Profile" },
  ];

  return (
    <nav className="sidebar">
      <ul className="sidebar-nav">
        {menuItems.map((item) => (
          <li key={item.path}>
            <NavLink
              to={item.path}
              className={({ isActive }) =>
                isActive || location.pathname === item.path ? "active" : ""
              }
            >
              <span className="icon">{item.icon}</span>
              {item.label}
            </NavLink>
          </li>
        ))}
      </ul>
    </nav>
  );
};

export default Sidebar;
