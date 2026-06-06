export const AUTH_KEY = "acps_auth";

export function isAuthed(): boolean {
  if (typeof window === "undefined") return false;
  return localStorage.getItem(AUTH_KEY) === "admin";
}

export function login(username: string, password: string): boolean {
  if (username === "admin" && password === "admin") {
    localStorage.setItem(AUTH_KEY, "admin");
    return true;
  }
  return false;
}

export function logout() {
  localStorage.removeItem(AUTH_KEY);
}