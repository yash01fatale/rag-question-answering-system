import React, { useState, useRef, useEffect } from "react";
import { Upload, Send } from "lucide-react";
import { motion } from "framer-motion";

const API_BASE = ""; // IMPORTANT: same origin as FastAPI

export default function App() {
  const [messages, setMessages] = useState([]);
  const [question, setQuestion] = useState("");
  const [loading, setLoading] = useState(false);
  const chatRef = useRef(null);
  const [docs, setDocs] = useState([]);
  const [status, setStatus] = useState({
  state: "idle",
  current_file: null,
  step: null
});

  // restore chat
  useEffect(() => {
    const saved = localStorage.getItem("chat");
    if (saved) setMessages(JSON.parse(saved));
  }, []);

  // fetch documents
  const loadDocs = async () => {
    const res = await fetch(`${API_BASE}/documents`);
    const data = await res.json();
    setDocs(data.documents || []);
  };

  useEffect(() => {
    loadDocs();
  }, []);

  useEffect(() => {
    localStorage.setItem("chat", JSON.stringify(messages));
  }, [messages]);

  useEffect(() => {
    chatRef.current?.scrollTo(0, chatRef.current.scrollHeight);
  }, [messages, loading]);
  useEffect(() => {
  const interval = setInterval(async () => {
    const res = await fetch("/status");
    const data = await res.json();
    setStatus(data);
  }, 1000);

  return () => clearInterval(interval);
}, []);

  // upload document
  const upload = async (e) => {
    const file = e.target.files[0];
    if (!file) return;

    const formData = new FormData();
    formData.append("file", file); // MUST be "file"

    const res = await fetch(`${API_BASE}/upload`, {
      method: "POST",
      body: formData,
    });
    setDocs((prev) => [...prev, file.name]);

setStatus({
  state: "uploading",
  current_file: file.name,
  step: "Uploading file"
});


    if (!res.ok) {
      alert("Upload failed");
      return;
    }

    await loadDocs();
  };

  // ask question
  const ask = async () => {
    if (!question.trim()) return;

    const newMessages = [...messages, { text: question, user: true }];
    setMessages(newMessages);
    setQuestion("");
    setLoading(true);

    const res = await fetch(
      `${API_BASE}/ask?question=${encodeURIComponent(question)}`,
      { method: "POST" }
    );

    const data = await res.json();
    const text = data.answer || "No answer found.";

    setMessages([...newMessages, { text: "", user: false }]);

    let i = 0;
    const interval = setInterval(() => {
      i++;
      setMessages((prev) => {
        const copy = [...prev];
        copy[copy.length - 1].text = text.slice(0, i);
        return copy;
      });
      if (i >= text.length) clearInterval(interval);
    }, 15);

    setLoading(false);
  };

  const handleKey = (e) => {
    if (e.key === "Enter") ask();
  };

  return (
    <div className="flex h-screen bg-slate-950 text-white">
      {/* Sidebar */}
      <div className="hidden md:flex w-72 bg-slate-900 p-6 border-r border-slate-800 flex-col">
        <h1 className="text-2xl font-bold mb-6">DocAI</h1>

        <label className="flex items-center gap-2 bg-slate-800 p-3 rounded cursor-pointer hover:bg-slate-700 transition">
          <Upload size={18} />
          Upload Document
          <input type="file" hidden onChange={upload} />
        </label>

        <h3 className="mt-6 text-slate-400 text-sm">Documents</h3>

        <div className="mt-2 space-y-2 overflow-y-auto">
          {docs.map((d, i) => (
            <div key={i} className="bg-slate-800 p-2 rounded text-sm truncate">
              {d}
            </div>
          ))}
        </div>
        {status.state !== "idle" && (
  <div className="mx-auto mt-4 max-w-4xl bg-slate-800 border border-slate-700 rounded-xl p-4">
    <div className="text-sm text-slate-300">
      <span className="font-semibold text-emerald-400">
        {status.current_file}
      </span>
    </div>

    <div className="mt-2 flex items-center gap-2">
      <div className="h-2 w-2 rounded-full bg-emerald-500 animate-pulse"></div>
      <span className="text-sm">{status.step}</span>
    </div>
  </div>
)}

        <button
          onClick={async () => {
            await fetch(`${API_BASE}/documents`, { method: "DELETE" });
            setDocs([]);
          }}
          className="mt-4 bg-red-600 p-2 rounded hover:bg-red-500"
        >
          Clear Docs
        </button>
      </div>

      {/* Main Chat */}
      <div className="flex-1 flex flex-col">
        <div className="p-4 border-b border-slate-800 bg-slate-900/50">
          <h2 className="text-lg font-semibold text-center">
            Document AI Assistant
          </h2>
        </div>

        <div
          ref={chatRef}
          className="flex-1 overflow-y-auto px-4 md:px-32 py-8 space-y-6"
        >
          {messages.length === 0 && (
            <div className="text-center text-slate-400 mt-20">
              Upload a document and ask a question to begin.
            </div>
          )}

          {messages.map((m, i) => (
            <motion.div
              key={i}
              initial={{ opacity: 0, y: 10 }}
              animate={{ opacity: 1, y: 0 }}
              className={`max-w-3xl p-5 rounded-2xl ${
                m.user
                  ? "bg-emerald-600 ml-auto"
                  : "bg-slate-800 border border-slate-700"
              }`}
            >
              {m.text}
            </motion.div>
          ))}

          {loading && (
            <motion.div
              animate={{ opacity: [0.4, 1, 0.4] }}
              transition={{ repeat: Infinity, duration: 1 }}
              className="bg-slate-700 p-5 rounded-2xl max-w-3xl"
            >
              Thinking...
            </motion.div>
          )}
        </div>

        <div className="p-4 border-t border-slate-800 bg-slate-900/50">
          <div className="flex gap-2 max-w-4xl mx-auto">
            <input
              value={question}
              onChange={(e) => setQuestion(e.target.value)}
              onKeyDown={handleKey}
              placeholder="Ask a question..."
              className="flex-1 bg-slate-800 p-4 rounded-xl outline-none border border-slate-700 focus:border-emerald-500"
            />
            <button
              onClick={ask}
              className="bg-emerald-600 px-6 rounded-xl hover:bg-emerald-500"
            >
              <Send size={18} />
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}
