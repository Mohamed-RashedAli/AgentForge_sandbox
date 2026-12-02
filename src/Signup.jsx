import { useState } from "react";

function Signup() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [passwordConfirmation, setPasswordConfirmation] = useState("");
  const [errors, setErrors] = useState({});
  const [message, setMessage] = useState("");

  const validate = () => {
    const newErrors = {};
    if (!email) newErrors.email = "Email is required";
    else if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) newErrors.email = "Invalid email";
    if (!password) newErrors.password = "Password is required";
    else if (password.length < 6) newErrors.password = "Password must be at least 6 characters";
    if (password !== passwordConfirmation) newErrors.passwordConfirmation = "Passwords do not match";
    return newErrors;
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    const validationErrors = validate();
    if (Object.keys(validationErrors).length) {
      setErrors(validationErrors);
      return;
    }
    setErrors({});
    try {
      const res = await fetch("/v1/signup", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email, password, passwordConfirmation })
      });
      if (!res.ok) {
        const err = await res.json();
        setMessage(err.message || "Signup failed");
        return;
      }
      const data = await res.json();
      setMessage(`Signed up as ${data.email}`);
    } catch (err) {
      setMessage("Network error");
    }
  };

  return (
    <div style={{ minHeight: "100vh", backgroundColor: "#e0f0ff", display: "flex", alignItems: "center", justifyContent: "center" }}>
      <form onSubmit={handleSubmit} style={{ background: "#fff", padding: "2rem", borderRadius: "8px", boxShadow: "0 2px 8px rgba(0,0,0,0.1)", minWidth: "300px" }}>
        <h2 style={{ marginBottom: "1rem", textAlign: "center" }}>Sign Up</h2>
        <div style={{ marginBottom: "0.5rem" }}>
          <label>Email</label>
          <input type="email" value={email} onChange={e => setEmail(e.target.value)} style={{ width: "100%" }} />
          {errors.email && <div style={{ color: "red", fontSize: "0.8rem" }}>{errors.email}</div>}
        </div>
        <div style={{ marginBottom: "0.5rem" }}>
          <label>Password</label>
          <input type="password" value={password} onChange={e => setPassword(e.target.value)} style={{ width: "100%" }} />
          {errors.password && <div style={{ color: "red", fontSize: "0.8rem" }}>{errors.password}</div>}
        </div>
        <div style={{ marginBottom: "0.5rem" }}>
          <label>Confirm Password</label>
          <input type="password" value={passwordConfirmation} onChange={e => setPasswordConfirmation(e.target.value)} style={{ width: "100%" }} />
          {errors.passwordConfirmation && <div style={{ color: "red", fontSize: "0.8rem" }}>{errors.passwordConfirmation}</div>}
        </div>
        <button type="submit" style={{ width: "100%", padding: "0.5rem", marginTop: "1rem" }}>Sign Up</button>
        {message && <div style={{ marginTop: "1rem", textAlign: "center" }}>{message}</div>}
      </form>
    </div>
  );
}

export default Signup;
