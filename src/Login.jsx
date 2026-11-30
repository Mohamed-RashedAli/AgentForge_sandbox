import { useState, useCallback } from "react";

export default function Login() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");

  const handleSubmit = useCallback(
    (e) => {
      e.preventDefault();
      // Simple handling: log credentials
      console.log("Login attempt:", { email, password });
    },
    [email, password]
  );

  return (
    <form onSubmit={handleSubmit} style={formStyle}>
      <h2>Login</h2>
      <div style={fieldStyle}>
        <label htmlFor="email">Email:</label>
        <input
          id="email"
          type="email"
          value={email}
          onChange={(e) => setEmail(e.target.value)}
          required
        />
      </div>
      <div style={fieldStyle}>
        <label htmlFor="password">Password:</label>
        <input
          id="password"
          type="password"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
          required
        />
      </div>
      <button type="submit">Login</button>
    </form>
  );
}

const formStyle = {
  maxWidth: "300px",
  margin: "0 auto",
  padding: "1rem",
  border: "1px solid #ccc",
  borderRadius: "4px",
};

const fieldStyle = {
  marginBottom: "0.5rem",
  display: "flex",
  flexDirection: "column",
};