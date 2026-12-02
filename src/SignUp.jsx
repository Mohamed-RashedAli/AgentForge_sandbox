import { useState } from "react";

function SignUp() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [confirm, setConfirm] = useState("");
  const [error, setError] = useState("");
  const [success, setSuccess] = useState("");

  const validate = () => {
    if (!email || !password || !confirm) return "All fields are required.";
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    if (!emailRegex.test(email)) return "Invalid email format.";
    if (password !== confirm) return "Passwords do not match.";
    return "";
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    setSuccess("");
    const validationError = validate();
    if (validationError) {
      setError(validationError);
      return;
    }
    try {
      const res = await fetch("/signup", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email, password })
      });
      const data = await res.json();
      if (res.ok) {
        setSuccess(data.message || "Sign up successful!");
        setEmail("");
        setPassword("");
        setConfirm("");
      } else {
        setError(data.error || "Sign up failed.");
      }
    } catch (e) {
      setError("Network error.");
    }
  };

  return (
    <div style={{ minHeight: "100vh", backgroundColor: "#0000FF", display: "flex", alignItems: "center", justifyContent: "center" }}>
      <form onSubmit={handleSubmit} style={{ background: "#fff", padding: "2rem", borderRadius: "8px", maxWidth: "400px", width: "100%" }}>
        <h2 style={{ marginBottom: "1rem", textAlign: "center" }}>Sign Up</h2>
        {error && <div style={{ color: "red", marginBottom: "0.5rem" }}>{error}</div>}
        {success && <div style={{ color: "green", marginBottom: "0.5rem" }}>{success}</div>}
        <div style={{ marginBottom: "0.5rem" }}>
          <label>Email</label>
          <input type="email" value={email} onChange={(e) => setEmail(e.target.value)} required style={{ width: "100%" }} />
        </div>
        <div style={{ marginBottom: "0.5rem" }}>
          <label>Password</label>
          <input type="password" value={password} onChange={(e) => setPassword(e.target.value)} required style={{ width: "100%" }} />
        </div>
        <div style={{ marginBottom: "0.5rem" }}>
          <label>Confirm Password</label>
          <input type="password" value={confirm} onChange={(e) => setConfirm(e.target.value)} required style={{ width: "100%" }} />
        </div>
        <button type="submit" style={{ width: "100%", padding: "0.5rem", marginTop: "1rem" }}>Sign Up</button>
      </form>
    </div>
  );
}

export default SignUp;
