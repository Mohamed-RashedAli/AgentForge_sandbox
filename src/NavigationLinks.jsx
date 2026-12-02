import React from "react";

export default function NavigationLinks({ page, setPage }) {
  const handleClick = (e) => {
    e.preventDefault();
    setPage(page === "signin" ? "signup" : "signin");
  };

  const linkText = page === "signin"
    ? "Don't have an account? Sign up"
    : "Already have an account? Sign in";

  return (
    <p className="navigation-link">
      <button
        onClick={handleClick}
        className="link-button"
        style={{
          background: "none",
          border: "none",
          color: "inherit",
          textDecoration: "underline",
          cursor: "pointer",
          font: "inherit",
          padding: 0,
        }}
      >
        {linkText}
      </button>
    </p>
  );
}
