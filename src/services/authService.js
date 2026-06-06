// src/services/authService.js
import api from "./api";

const TOKEN_KEY = "auth_token";
const USER_KEY = "auth_user";

const authService = {
  /**
   * POST /api/login
   * Stores the JWT token and username in localStorage on success.
   *
   * @param {string} username
   * @param {string} password
   * @returns {Promise<{ success: boolean, token: string, username: string }>}
   */
  async login(username, password) {
    const response = await api.post("/login", { username, password });
    const { success, token, username: user } = response.data;

    if (success && token) {
      localStorage.setItem(TOKEN_KEY, token);
      localStorage.setItem(USER_KEY, user || username);
    }

    return response.data;
  },

  /**
   * Remove auth data from localStorage (client-side logout).
   */
  logout() {
    localStorage.removeItem(TOKEN_KEY);
    localStorage.removeItem(USER_KEY);
  },

  /**
   * Returns true when a token exists in localStorage.
   * Note: The token may be expired — the server will reject it with 401.
   */
  isAuthenticated() {
    return Boolean(localStorage.getItem(TOKEN_KEY));
  },

  /**
   * Returns the stored username, or null if not logged in.
   */
  getUser() {
    return localStorage.getItem(USER_KEY);
  },

  /**
   * Returns the raw JWT token string, or null.
   */
  getToken() {
    return localStorage.getItem(TOKEN_KEY);
  },

  /**
   * GET /api/verify
   * Ping the server to confirm the current token is still valid.
   *
   * @returns {Promise<{ success: boolean, user: string }>}
   */
  async verifyToken() {
    const response = await api.get("/verify");
    return response.data;
  },
};

export default authService;
