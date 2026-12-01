import React from "react";

export default function NavigationLinks() {
  return (
    <nav className="navigation-links" style={{ marginBottom: "1rem" }}>
      <a href="/signin" style={{ marginRight: "1rem" }}>Sign In</a>
      <a href="/signup">Sign Up</a>
    </nav>
  );
}
