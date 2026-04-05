import { useState } from "react";
import { Button, Input, Text, View } from "@tarojs/components";
import { sendChat } from "../../services/api";

export default function ChatPage() {
  const [input, setInput] = useState("");
  const [result, setResult] = useState("");

  const onSubmit = async () => {
    if (!input.trim()) return;
    const reply = await sendChat(input);
    setResult(reply);
  };

  return (
    <View>
      <Text>葆婴AI智能健康助手（小程序）</Text>
      <Input value={input} onInput={(e) => setInput(e.detail.value)} />
      <Button onClick={onSubmit}>发送</Button>
      <Text>{result}</Text>
    </View>
  );
}
