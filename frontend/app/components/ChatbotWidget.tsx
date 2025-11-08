"use client";
import React, { useState } from "react";
import axios from "axios";

export default function ChatbotWidget() {
  const [prompt, setPrompt] = useState("");
  const [messages, setMessages] = useState<{from:string, text:string}[]>([]);

  async function send() {
    if (!prompt) return;
    setMessages(prev => [...prev, {from: "user", text: prompt}]);
    setPrompt("");
    try {
      const res = await axios.post(`${process.env.NEXT_PUBLIC_API_BASE || "http://localhost:8000"}/chat/`, { query: prompt });
      setMessages(prev => [...prev, {from:"bot", text: res.data.answer}]);
    } catch (err) {
      console.error(err);
      setMessages(prev => [...prev, {from:"bot", text: "Chatbot error (see console)"}]);
    }
  }

  return (
    <div style={{position:"fixed", right:20, bottom:20, width:320, background:"#fff", border:"1px solid #ddd", borderRadius:8, padding:10}}>
      <div style={{height:200, overflowY:"auto"}}>
        {messages.map((m,i)=>(
          <div key={i} style={{textAlign: m.from === "user" ? "right" : "left", margin:6}}>
            <div style={{display:"inline-block", padding:8, borderRadius:6, background: m.from==="user" ? "#e6f7ff" : "#f0f0f0"}}>{m.text}</div>
          </div>
        ))}
      </div>
      <div style={{display:"flex", gap:8}}>
        <input value={prompt} onChange={e=>setPrompt(e.target.value)} style={{flex:1}}/>
        <button onClick={send}>Send</button>
      </div>
    </div>
  );
}

