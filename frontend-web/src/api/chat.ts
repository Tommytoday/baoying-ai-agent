import axios from "axios";

const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || "http://localhost:8000/api/v1"
});

export async function sendChat(message: string) {
  const payload = {
    session_id: "demo-session",
    user_id: "demo-user",
    message,
    channel: "web"
  };
  const { data } = await api.post("/chat", payload);
  return data;
}
