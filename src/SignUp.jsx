import React, { useState } from "react";

export default function SignUp() {
  const [username, setUsername] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [errors, setErrors] = useState({});
  const [submitted, setSubmitted] = useState(false);

  const validate = () => {
    const newErrors = {};
    if (!username.trim()) newErrors.username = "Username is required";
    if (!email.trim()) newErrors.email = "Email is required";
    else if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) newErrors.email = "Invalid email";
    if (!password) newErrors.password = "Password is required";
    else if (password.length < 6) newErrors.password = "Password must be at least 6 characters";
    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    if (validate()) {
      // Simulate success navigation to Sign In
      setSubmitted(true);
    }
  };

  if (submitted) {
    return (
      <div style={styles.container}>
        <h2 style={styles.heading}>Sign Up Successful</h2>
        <p style={styles.text}>Redirecting to <a href="/signin" style={styles.link}>Sign In</a>...</p>
      </div>
    );
  }

  return (
    <div style={styles.container}>
      <h2 style={styles.heading}>Sign Up</h2>
      <form onSubmit={handleSubmit} style={styles.form} noValidate>
        <div style={styles.field}>
          <label htmlFor="username" style={styles.label}>Username</label>
          <input
            id="username"
            type="text"
            value={username}
            onChange={(e) => setUsername(e.target.value)}
            style={styles.input}
          />
          {errors.username && <span style={styles.error}>{errors.username}</span>}
        </div>
        <div style={styles.field}>
          <label htmlFor="email" style={styles.label}>Email</label>
          <input
            id="email"
            type="email"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
            style={styles.input}
          />
          {errors.email && <span style={styles.error}>{errors.email}</span>}
        </div>
        <div style={styles.field}>
          <label htmlFor="password" style={styles.label}>Password</label>
          <input
            id="password"
            type="password"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            style={styles.input}
          />
          {errors.password && <span style={styles.error}>{errors.password}</span>}
        </div>
        <button type="submit" style={styles.button}>Sign Up</button>
      </form>
      <p style={styles.text}>Already have an account? <a href="/signin" style={styles.link}>Sign In</a></p>
    </div>
  );
}

const styles = {
  container: {
    minHeight: "100vh",
    display: "flex",
    flexDirection: "column",
    justifyContent: "center",
    alignItems: "center",
    backgroundColor: "#0070f3", // blue background
    color: "#ffffff",
    padding: "1rem",
  },
  heading: {
    marginBottom: "1rem",
    fontSize: "2rem",
  },
  form: {
    width: "100%",
    maxWidth: "400px",
    display: "flex",
    flexDirection: "column",
    gap: "1rem",
  },
  field: {
    display: "flex",
    flexDirection: "column",
  },
  label: {
    marginBottom: "0.25rem",
    fontSize: "1rem",
  },
  input: {
    padding: "0.5rem",
    borderRadius: "4px",
    border: "none",
    fontSize: "1rem",
  },
  error: {
    marginTop: "0.25rem",
    color: "#ffdddd",
    fontSize: "0.875rem",
  },
  button: {
    padding: "0.75rem",
    backgroundColor: "#ffffff",
    color: "#0070f3",
    border: "none",
    borderRadius: "4px",
    fontSize: "1rem",
    cursor: "pointer",
  },
  text: {
    marginTop: "1rem",
    fontSize: "1rem",
  },
  link: {
    color: "#ffdd57",
    textDecoration: "underline",
  },
};
