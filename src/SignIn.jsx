import { useState } from "react";

function SignIn() {
  const [identifier, setIdentifier] = useState("");
  const [password, setPassword] = useState("");
  const [errors, setErrors] = useState({});

  const validate = () => {
    const newErrors = {};
    if (!identifier) {
      newErrors.identifier = "Identifier is required";
    } else if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(identifier)) {
      newErrors.identifier = "Enter a valid email";
    }
    if (!password) {
      newErrors.password = "Password is required";
    }
    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    if (validate()) {
      // Simulate successful login navigation
      window.location.href = "/dashboard";
    }
  };

  return (
    <div style={containerStyle}>
      <form onSubmit={handleSubmit} style={formStyle} noValidate>
        <h2 style={titleStyle}>Sign In</h2>
        <div style={fieldStyle}>
          <label htmlFor="identifier" style={labelStyle}>Email</label>
          <input
            id="identifier"
            type="email"
            value={identifier}
            onChange={(e) => setIdentifier(e.target.value)}
            style={inputStyle}
          />
          {errors.identifier && <span style={errorStyle}>{errors.identifier}</span>}
        </div>
        <div style={fieldStyle}>
          <label htmlFor="password" style={labelStyle}>Password</label>
          <input
            id="password"
            type="password"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            style={inputStyle}
          />
          {errors.password && <span style={errorStyle}>{errors.password}</span>}
        </div>
        <button type="submit" style={buttonStyle}>Login</button>
      </form>
    </div>
  );
}

// Styles
const containerStyle = {
  minHeight: "100vh",
  display: "flex",
  justifyContent: "center",
  alignItems: "center",
  backgroundColor: "#0066ff",
  padding: "1rem",
};

const formStyle = {
  backgroundColor: "#ffffff",
  padding: "2rem",
  borderRadius: "8px",
  maxWidth: "400px",
  width: "100%",
  boxSizing: "border-box",
};

const titleStyle = {
  marginBottom: "1rem",
  color: "#0066ff",
  textAlign: "center",
};

const fieldStyle = {
  marginBottom: "1rem",
  display: "flex",
  flexDirection: "column",
};

const labelStyle = {
  marginBottom: "0.5rem",
  fontWeight: "bold",
  color: "#333333",
};

const inputStyle = {
  padding: "0.5rem",
  border: "1px solid #ccc",
  borderRadius: "4px",
  fontSize: "1rem",
};

const errorStyle = {
  marginTop: "0.25rem",
  color: "#d8000c",
  fontSize: "0.875rem",
};

const buttonStyle = {
  width: "100%",
  padding: "0.75rem",
  backgroundColor: "#0066ff",
  color: "#ffffff",
  border: "none",
  borderRadius: "4px",
  fontSize: "1rem",
  cursor: "pointer",
};

export default SignIn;
