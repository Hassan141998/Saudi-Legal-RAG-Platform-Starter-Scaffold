"use client";

import { useState, useRef, useEffect } from "react";
import Logo from "@/components/Logo";

type Source = { source: string; article?: string; score?: number };
type Message = { role: "human" | "ai"; content: string; sources?: Source[] };

const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";
const API_KEY = process.env.NEXT_PUBLIC_API_KEY || "";

export default function ChatPage() {
  const [messages, setMessages] = useState<Message[]>([
    {
      role: "ai",
      content:
        "مرحبًا، أنا مساعدك القانوني الذكي. اسألني عن أي نظام أو مادة قانونية، وسأجيبك استنادًا إلى قاعدة البيانات المعتمدة فقط.",
    },
  ]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);
  const scrollRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    scrollRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  async function sendMessage() {
    if (!input.trim() || loading) return;
    const query = input.trim();
    const nextMessages: Message[] = [...messages, { role: "human", content: query }];
    setMessages(nextMessages);
    setInput("");
    setLoading(true);

    try {
      const res = await fetch(`${API_URL}/chat`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          "x-api-key": API_KEY,
        },
        body: JSON.stringify({
          query,
          chat_history: nextMessages
            .filter((m) => m.role === "human" || m.role === "ai")
            .slice(-6)
            .map((m) => ({ role: m.role, content: m.content })),
        }),
      });
      const data = await res.json();
      setMessages((prev) => [
        ...prev,
        { role: "ai", content: data.answer, sources: data.sources },
      ]);
    } catch (err) {
      setMessages((prev) => [
        ...prev,
        { role: "ai", content: "حدث خطأ أثناء الاتصال بالخادم. حاول مرة أخرى." },
      ]);
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="flex h-screen">
      {/* Sidebar — sits on the right in RTL automatically because of dir="rtl" */}
      <aside className="hidden md:flex w-64 flex-col border-e border-brass/15 bg-ink2 text-parchment p-5">
        <div className="flex items-center gap-3 mb-8">
          <Logo />
          <h1 className="text-base font-semibold leading-tight">
            المستشار
            <br />
            القانوني
          </h1>
        </div>
        <nav className="flex flex-col gap-1.5 text-sm text-parchment/75">
          <span className="px-3 py-2 rounded-lg bg-brass/15 text-parchment border-s-2 border-brass">
            محادثة جديدة
          </span>
          <span className="px-3 py-2 rounded-lg hover:bg-white/5 cursor-pointer transition-colors">
            صياغة صحيفة دعوى
          </span>
          <span className="px-3 py-2 rounded-lg hover:bg-white/5 cursor-pointer transition-colors">
            سجل الاستشارات
          </span>
        </nav>
        <div className="mt-auto text-xs text-parchment/40 leading-relaxed">
          مدعوم بأنظمة المملكة العربية السعودية
          <br />
          الإجابات مبنية على مصادر موثّقة فقط
        </div>
      </aside>

      {/* Chat column */}
      <main className="flex-1 flex flex-col">
        {/* Hero strip carrying the signature geometric pattern — shown once, quietly */}
        <div
          className="relative border-b border-brass/15 px-6 py-5 bg-ink2/60 bg-star-weave bg-repeat"
          style={{ backgroundSize: "120px 120px" }}
        >
          <div className="relative flex items-center justify-between">
            <div>
              <p className="text-sm text-brass tracking-wide">نظام الاسترجاع القانوني الذكي</p>
              <p className="text-xs text-parchment/50 mt-0.5">
                إجابات موثّقة بمصدرها من الأنظمة السعودية — لا تخمين، لا اجتهاد
              </p>
            </div>
          </div>
        </div>

        <div className="flex-1 overflow-y-auto p-6 space-y-4">
          {messages.map((m, i) => (
            <div
              key={i}
              className={`flex ${m.role === "human" ? "justify-start" : "justify-end"}`}
            >
              <div
                className={`chat-bubble max-w-xl rounded-b-2xl p-4 text-sm leading-relaxed ${
                  m.role === "human"
                    ? "bg-ink2 border border-brass/20 text-parchment"
                    : "bg-emerald text-parchment"
                }`}
              >
                <p className="whitespace-pre-wrap">{m.content}</p>
                {m.sources && m.sources.length > 0 && (
                  <div className="mt-2 pt-2 border-t border-white/15 text-xs opacity-75 space-y-1">
                    {m.sources.map((s, j) => (
                      <div key={j}>
                        📄 {s.source}
                        {s.article ? ` — ${s.article}` : ""}
                      </div>
                    ))}
                  </div>
                )}
              </div>
            </div>
          ))}
          {loading && (
            <div className="flex justify-end">
              <div className="chat-bubble bg-emerald/70 text-parchment rounded-b-2xl p-4 text-sm">
                جارٍ البحث في قاعدة البيانات القانونية...
              </div>
            </div>
          )}
          <div ref={scrollRef} />
        </div>

        <div className="border-t border-brass/15 p-4 bg-ink2/40">
          <div className="flex gap-2">
            <input
              value={input}
              onChange={(e) => setInput(e.target.value)}
              onKeyDown={(e) => e.key === "Enter" && sendMessage()}
              placeholder="اكتب سؤالك القانوني هنا..."
              className="flex-1 rounded-xl border border-brass/25 bg-ink text-parchment placeholder:text-parchment/40 px-4 py-3 text-sm focus:outline-none focus:ring-2 focus:ring-emerald"
              dir="rtl"
            />
            <button
              onClick={sendMessage}
              disabled={loading}
              className="rounded-xl bg-brass text-ink px-5 py-3 text-sm font-medium disabled:opacity-50 hover:bg-brass/90 transition-colors"
            >
              إرسال
            </button>
          </div>
        </div>
      </main>
    </div>
  );
}
