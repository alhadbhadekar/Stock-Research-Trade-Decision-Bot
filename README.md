# 📈 Stock Research & Trade Decision Bot

A command-line, agent-based application built using **OpenAI Agents SDK** that performs real-time stock research and generates a structured trade decision based on market data.

This project demonstrates a **multi-agent workflow** where:

1. A **Stock Research Agent** gathers and summarizes up-to-date market information using web search.
2. A **Trade Decision Agent** analyzes that research and produces a clear, risk-aware trading stance.

> ⚠️ This tool provides **general market-oriented analysis only**. It does **not** offer personal investment advice.

---

## 🧠 Architecture Overview

The system is composed of two cooperating OpenAI Agents:

### 1️⃣ Stock Research Agent

* Uses `WebSearchTool` to fetch recent news, pricing context, and analyst sentiment
* Produces a **plain-text research summary** in strict JSON format
* Avoids financial jargon, markdown, or formatting

### 2️⃣ Trade Decision Agent

* Consumes the research summary
* Evaluates sentiment (Bullish / Bearish / Neutral)
* Outputs a structured trade assessment:

  * Buy / Hold / Sell
  * Key reasons
  * Risk factors

Both agents are enforced with **Pydantic schemas** to guarantee valid, machine-readable outputs.

---

## ✨ Example Interaction

```text
📈 Stock Research & Trade Decision Bot (type 'exit' to quit)

You: NVDA

📊 Stock: NVDA
🔹 Current View: Bullish
🟢 Suggested Action: Buy
📌 Key Reasons: Strong demand for GPUs in gaming and AI sectors. Recent financial growth and positive market outlook. Leadership in technology innovation.
⚠️ Risk Factors: Market volatility and competition from other tech companies. Potential supply chain issues affecting production.
==================================================
```

---

## 🛠️ Tech Stack

* **Python 3.10+**
* **OpenAI Agents SDK**
* **Pydantic v2** (schema enforcement)
* **AsyncIO** (non-blocking execution)
* **WebSearchTool** (real-time market data)

---

## 📦 Installation

### 1️⃣ Create and activate a virtual environment

```bash
python -m venv venv
source venv/bin/activate
```

### 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

Example `requirements.txt`:

```txt
openai-agents
pydantic>=2.0
python-dotenv
httpx
requests
```

---

## 🔐 Environment Setup

Set your OpenAI API key **before running** the app.

### macOS / Linux

```bash
export OPENAI_API_KEY="sk-xxxxxxxxxxxxxxxx"
```

### Windows (PowerShell)

```powershell
setx OPENAI_API_KEY "sk-xxxxxxxxxxxxxxxx"
```

Alternatively, create a `.env` file:

```env
OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxx
```

---

## ▶️ Running the Bot

```bash
python main.py
```

Type a stock ticker or company name (e.g., `NVDA`, `AAPL`, `TSLA`).

Exit anytime by typing:

```text
exit
```

---

## 📂 Project Structure

```text
openai_agent_workflow_agent_sdk/
├── main.py            # CLI entry point
├── agent_code.py      # Agent definitions & workflow logic
├── requirements.txt   # Python dependencies
├── .env               # (optional) API key
└── README.md
```

---

## 🧩 Key Design Decisions

* **Strict JSON enforcement** prevents malformed outputs
* **Zero markdown policy** ensures schema safety
* **Agent chaining** allows clear separation of concerns
* **Risk-aware language** avoids personal financial advice

---

## 🚀 Possible Extensions

* FastAPI or Streamlit UI
* Price caching and rate-limit handling
* Retry-on-validation-failure guardrails
* Additional agents (Technical Analysis, Risk Scoring)
* Persistent conversation memory

---

## 📜 Disclaimer

This project is for **educational and research purposes only**. All outputs are generalized market assessments and should not be interpreted as financial, investment, or trading advice.

---

Built with ❤️ using **OpenAI Agen
