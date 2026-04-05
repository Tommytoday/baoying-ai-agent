import { useState } from "react";
import { sendChat } from "../api/chat";

function App() {
  const [input, setInput] = useState("");
  const [messages, setMessages] = useState<string[]>([]);

  const onSend = async () => {
    if (!input.trim()) return;
    const userText = `你：${input}`;
    setMessages((prev) => [...prev, userText]);
    const result = await sendChat(input);
    setMessages((prev) => [...prev, `助手：${result.response}`]);
    setInput("");
  };

  return (
    <div className="container">
      <h1>葆婴AI智能健康助手</h1>
      <p>支持官网、微信小程序、App H5 多渠道接入</p>
      <div className="chat-box">
        {messages.map((item, idx) => (
          <div key={idx} className="message-item">
            {item}
          </div>
        ))}
      </div>
      <div className="toolbar">
        <input value={input} onChange={(e) => setInput(e.target.value)} placeholder="请输入您的问题..." />
        <button onClick={onSend}>发送</button>
      </div>
    </div>
  );
}

export default App;
