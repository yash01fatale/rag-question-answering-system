import React, { useState, useRef, useEffect } from "react";
import { Upload, Send, FileText } from "lucide-react";
import { motion } from "framer-motion";

export default function App() {
  const chatRef = useRef(null);

  const [messages, setMessages] = useState([]);
  const [question, setQuestion] = useState("");
  const [loading, setLoading] = useState(false);
  const [docs, setDocs] = useState([]);
  const [status, setStatus] = useState({
    state: "idle",
    current_file: null,
    step: null,
  });

  /* ===============================
     INITIAL LOAD (CLEAR CHAT)
  =============================== */
  useEffect(() => {
    setMessages([]); // clear chat on reload (as requested)
    loadDocs();
  }, []);

  /* ===============================
     AUTO SCROLL
  =============================== */
  useEffect(() => {
    chatRef.current?.scrollTo({
      top: chatRef.current.scrollHeight,
      behavior: "smooth",
    });
  }, [messages, loading]);

  /* ===============================
     STATUS POLLING
  =============================== */
  useEffect(() => {
    const interval = setInterval(async () => {
      try {
        const res = await fetch("/status");
        if (!res.ok) return;
        const data = await res.json();
        setStatus(data);
      } catch {
        // backend idle / restarting
      }
    }, 1000);

    return () => clearInterval(interval);
  }, []);

  /* ===============================
     LOAD DOCUMENTS
  =============================== */
  const loadDocs = async () => {
    try {
      const res = await fetch("/documents");
      if (!res.ok) return;
      const data = await res.json();
      setDocs(data.documents || []);
    } catch {}
  };

  /* ===============================
     UPLOAD DOCUMENT
  =============================== */
  const upload = async (e) => {
  const file = e.target.files[0];
  if (!file) return;

  const formData = new FormData();
  formData.append("file", file);

  try {
    const res = await fetch("/upload", {
      method: "POST",
      body: formData,
    });

    if (!res.ok) throw new Error();

    // 🔑 REFRESH DOCUMENT LIST
    await loadDocs();

    alert("Upload successful ✔");
  } catch {
    alert("Upload failed. Check backend logs.");
  }
};

const clearChat = () => {
  setMessages([]);
  localStorage.removeItem("chat");
};

  /* ===============================
     ASK QUESTION (JSON BODY ✔)
  =============================== */
  const ask = async () => {
    if (!question.trim() || loading) return;

    const userText = question;
    setMessages((prev) => [...prev, { text: userText, user: true }]);
    setQuestion("");
    setLoading(true);

    
  try {
    const res = await fetch("/ask", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ question: userText }),
    });

    const data = await res.json();

    setMessages(prev => [
      ...prev,
      {
        text: data.answer || "No relevant information found.",
        user: false,
      },
    ]);
  } catch {
    setMessages(prev => [
      ...prev,
      { text: "Server error. Try again.", user: false },
    ]);
  } finally {
    setLoading(false);
  }
};

  const handleKey = (e) => {
    if (e.key === "Enter") ask();
  };

  /* ===============================
     UI
  =============================== */
  return (
    <div className="flex h-screen bg-gradient-to-br from-slate-950 via-slate-900 to-black text-white">

      {/* ===== Sidebar ===== */}
      <aside className="hidden md:flex w-80 flex-col p-6 border-r border-slate-800 bg-slate-900/60 backdrop-blur">
        <h1 className="text-3xl font-bold mb-8">
          <span className="text-emerald-400">Doc</span>AI
        </h1>

        <label className="flex items-center gap-3 p-4 rounded-xl cursor-pointer bg-emerald-600/10 border border-emerald-500/30 hover:bg-emerald-600/20 transition">
          <Upload size={18} />
          <span className="font-medium">Upload Document</span>
          <input type="file" hidden onChange={upload} />
        </label>

        <h3 className="mt-8 text-xs uppercase tracking-wider text-slate-400">
          Documents
        </h3>
        <button
  onClick={clearChat}
  className="mt-3 bg-slate-700 hover:bg-slate-600 p-2 rounded-xl text-sm"
>
  Clear Chat
</button>


        <div className="mt-3 space-y-2 overflow-y-auto">
          {docs.map((d, i) => (
            <div
              key={i}
              className="flex items-center gap-2 bg-slate-800/70 p-3 rounded-lg text-sm"
            >
              <FileText size={16} className="text-emerald-400" />
              <span className="truncate">{d}</span>
            </div>
          ))}
        </div>

        {status.state !== "idle" && (
          <div className="mt-6 bg-slate-800/60 border border-slate-700 rounded-xl p-4">
            <div className="text-xs text-slate-400 mb-1">Processing</div>
            <div className="text-sm font-semibold text-emerald-400 truncate">
              {status.current_file}
            </div>
            <div className="mt-2 flex items-center gap-2">
              <div className="h-2 w-2 rounded-full bg-emerald-400 animate-pulse" />
              <span className="text-xs text-slate-300">{status.step}</span>
            </div>
          </div>
        )}

        <button
          onClick={async () => {
            await fetch("/documents", { method: "DELETE" });
            setDocs([]);
            setMessages([]);
          }}
          className="mt-auto bg-red-600/80 hover:bg-red-600 transition p-3 rounded-xl"
        >
          Clear Docs
        </button>
      </aside>

      {/* ===== Chat ===== */}
      <main className="flex-1 flex flex-col">
        <header className="p-5 border-b border-slate-800 bg-slate-900/40 text-center font-semibold">
          Document AI Assistant
        </header>

        <section
          ref={chatRef}
          className="flex-1 overflow-y-auto px-6 md:px-32 py-10 space-y-6"
        >
          {messages.length === 0 && (
            <div className="text-center text-slate-400 mt-24">
              Upload a document and ask questions about it.
            </div>
          )}

          {messages.map((m, i) => (
            <motion.div
              key={i}
              initial={{ opacity: 0, y: 10 }}
              animate={{ opacity: 1, y: 0 }}
              className={`max-w-3xl px-6 py-4 rounded-2xl ${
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
              className="bg-slate-800 border border-slate-700 px-6 py-4 rounded-2xl max-w-3xl"
            >
              Thinking…
            </motion.div>
          )}
        </section>

        <footer className="p-5 border-t border-slate-800 bg-slate-900/40">
          <div className="flex gap-3 max-w-4xl mx-auto">
            <input
              value={question}
              onChange={(e) => setQuestion(e.target.value)}
              onKeyDown={handleKey}
              placeholder="Ask something about the document…"
              className="flex-1 bg-slate-800 px-5 py-4 rounded-xl border border-slate-700 focus:border-emerald-500 outline-none"
            />
            <button
              onClick={ask}
              disabled={loading}
              className="bg-emerald-600 hover:bg-emerald-500 transition px-6 rounded-xl"
            >
              <Send size={18} />
            </button>
          </div>
        </footer>
      </main>
    </div>
  );
}
