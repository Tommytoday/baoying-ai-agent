import Taro from "@tarojs/taro";

const BASE_URL = process.env.TARO_APP_API_BASE_URL || "http://localhost:8000/api/v1";

export async function sendChat(message: string): Promise<string> {
  const resp = await Taro.request({
    url: `${BASE_URL}/chat`,
    method: "POST",
    data: {
      session_id: "miniapp-session",
      user_id: "miniapp-user",
      message,
      channel: "miniapp"
    }
  });
  const data = resp.data as { response: string };
  return data.response;
}
