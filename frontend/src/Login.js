import React, { useState } from "react";
import axios from "axios";
import "./Login.css";

const api = axios.create({
  baseURL: "http://localhost:8000",
});

function Login({ onLoginSuccess }) {
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError("");

    try {
      const response = await api.post("/login", { username, password });
      const { access_token } = response.data;

      // Store token in localStorage
      localStorage.setItem("token", access_token);

      // Notify parent component
      onLoginSuccess();
    } catch (err) {
      setError(err.response?.data?.detail || "Login failed");
    }
    setLoading(false);
  };

  return (
    <div className="login-container">
      <div className="login-card">
        <div className="login-header">
          <span className="brand-badge">📦</span>
          <h1>Telusko Trac</h1>
          <p>Please log in to continue</p>
        </div>

        <form onSubmit={handleSubmit} className="login-form">
          <input
            type="text"
            placeholder="Username"
            value={username}
            onChange={(e) => setUsername(e.target.value)}
            required
            autoFocus
          />
          <input
            type="password"
            placeholder="Password"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            required
          />

          {error && <div className="error-msg">{error}</div>}

          <button className="btn" type="submit" disabled={loading}>
            {loading ? "Logging in..." : "Log In"}
          </button>
        </form>

        <div className="login-hint">
          <small>Default: admin / admin123</small>
        </div>
      </div>
    </div>
  );
}

export default Login;