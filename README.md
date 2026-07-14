# 🤖 JARVIS — Autonomous AI Assistant

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![Claude](https://img.shields.io/badge/Claude_AI-D97757?logo=anthropic&logoColor=white)
![Telegram](https://img.shields.io/badge/Telegram_Bot-26A5E4?logo=telegram&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite&logoColor=white)

**Just A Rather Very Intelligent System** — a personal AI assistant built around a
tool-using **Claude** agent. It chats by text and voice, runs an autonomous
background loop, and **pings me on Telegram** only when something matters.

> A personal project exploring autonomous AI agents, LLM tool-use, and real-world
> integrations. This repo showcases the architecture and key modules.

---

## ✨ What it does

- 🧠 **Tool-using AI brain** — Claude with a set of tools (web search, scraping, memory, actions) running an agentic loop, not just chat.
- 📱 **Telegram notifications** — reaches me on my phone: *"act on your own, ping me only when it matters."* ([see the code →](examples/telegram_notify.py))
- 🗣️ **Voice in & out** — speech-to-text with faster-whisper (local), text-to-speech with a Mexican-Spanish voice.
- 🔁 **Autonomous think-loop** — a scheduler wakes the agent on an interval to research and surface opportunities on its own.
- 🔐 **Trust / safety system** — actions have risk levels; high-risk actions always wait for my approval before running.
- 💾 **Persistent memory** — remembers key facts across sessions (SQLite).
- 🌐 **PWA frontend** — mobile-first, installable web app.

## 🏗️ Architecture

```
┌──────────────┐   text / voice   ┌───────────────────────────┐
│  PWA (JS)    │ ───────────────► │  FastAPI backend          │
│  mobile-first│ ◄─────────────── │  REST + WebSocket          │
└──────────────┘   replies/audio  └────────────┬──────────────┘
                                                │
                        ┌───────────────────────┼───────────────────────┐
                        ▼                        ▼                       ▼
                ┌───────────────┐      ┌──────────────────┐    ┌─────────────────┐
                │ Claude "brain"│      │  Think-loop       │    │  Integrations   │
                │ tool-use loop │      │  (APScheduler)    │    │  Telegram       │
                │ + memory      │      │  autonomous cycles│    │  Voice (STT/TTS)│
                └───────┬───────┘      └──────────────────┘    │  Web scraping   │
                        │                                       └─────────────────┘
                        ▼
                 ┌──────────────┐
                 │  SQLite DB   │  memory · actions · settings
                 └──────────────┘
```

## 🛠️ Tech stack

| Layer | Tech |
|---|---|
| Backend | Python · FastAPI · uvicorn · WebSockets |
| AI | Claude (Anthropic SDK) with tool use + prompt caching |
| Voice | faster-whisper (STT, local) · edge-tts (TTS) |
| Automation | APScheduler · Playwright · DuckDuckGo search |
| Messaging | Telegram Bot API (httpx, async) |
| Data | SQLite (aiosqlite) |
| Frontend | HTML / JS PWA (service worker, offline-ready) |

## 📂 Featured code

- **[`examples/telegram_notify.py`](examples/telegram_notify.py)** — the async Telegram
  integration: sends messages to the user and auto-detects the chat id from the bot's
  updates. Clean, no hardcoded secrets (token/chat id come from settings).

## 🔑 What this project demonstrates

- Designing an **agentic LLM loop** (tools, memory, safety guardrails) rather than a single prompt.
- **Async Python** end to end (FastAPI, httpx, aiosqlite, APScheduler).
- Real **third-party integrations** (Telegram, speech, browser automation).
- Thinking about **safety**: risk levels, human-in-the-loop approval, secret masking.

---

<p align="center">
Built by <b><a href="https://github.com/Jesus-Jazisenot">Jesús Antonio</a></b> · Python · FastAPI · AI agents · available for freelance work 💬
</p>
