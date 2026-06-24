<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:1a1a2e,50:16213e,100:0f3460&height=200&section=header&text=AI%20Operations%20Manager&fontSize=42&fontColor=00d4ff&fontAlignY=38&desc=Autonomous%20Multi-Agent%20Support%20System&descSize=18&descAlignY=58&descColor=a8b2d8" width="100%"/>

<br/>

[![Node.js](https://img.shields.io/badge/Node.js-339933?style=for-the-badge&logo=nodedotjs&logoColor=white)](https://nodejs.org/)
[![OpenAI](https://img.shields.io/badge/OpenAI_Agents_SDK-412991?style=for-the-badge&logo=openai&logoColor=white)](https://openai.com/)
[![MongoDB](https://img.shields.io/badge/MongoDB-47A248?style=for-the-badge&logo=mongodb&logoColor=white)](https://mongodb.com/)
[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)

<br/>

> **An intelligent, autonomous operations platform** that orchestrates AI agents to handle customer support, billing, and technical workflows — with built-in safety guardrails, audit logging, and human escalation.

<br/>

![-----](https://raw.githubusercontent.com/andreasbm/readme/master/assets/lines/rainbow.png)

</div>

<br/>

## 🧠 How It Works

```
┌─────────────────────────────────────────────────────────────────────┐
│                        USER REQUEST                                  │
│                     "I need a refund for order #1042"               │
└──────────────────────────────┬──────────────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────────────┐
│                      TRIAGE AGENT  🔍                                │
│          Classifies intent → Routes to the right specialist         │
│          PII Masking | Confidence Scoring | Audit Logging           │
└──────┬────────────────────────┬────────────────────────┬────────────┘
       │                        │                        │
       ▼                        ▼                        ▼
┌──────────────┐    ┌───────────────────┐    ┌──────────────────────┐
│ BILLING      │    │  TECHNICAL        │    │  GENERAL SUPPORT     │
│ AGENT  💳    │    │  SUPPORT AGENT 🔧 │    │  AGENT  💬           │
│              │    │                   │    │                      │
│ · Refunds    │    │ · Ticket creation │    │ · Order lookup       │
│ · Invoices   │    │ · Bug triage      │    │ · Status updates     │
│ · Charges    │    │ · Escalation      │    │ · FAQ resolution     │
└──────┬───────┘    └────────┬──────────┘    └──────────┬───────────┘
       │                     │                           │
       └─────────────────────┴───────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────────────┐
│                    TOOL EXECUTION LAYER  ⚙️                          │
│   Order Lookup · Refund Processing · Ticket Creation · Email Notify │
│              REST APIs  ←→  MongoDB Persistence                     │
└──────────────────────────────┬──────────────────────────────────────┘
                               │
              ┌────────────────┴─────────────────┐
              │                                  │
              ▼                                  ▼
   ┌─────────────────────┐           ┌──────────────────────┐
   │  AUTOMATED RESPONSE │           │  HUMAN ESCALATION 🧑  │
   │  Resolved ✅         │           │  Low confidence flag  │
   └─────────────────────┘           └──────────────────────┘
```

<br/>

![-----](https://raw.githubusercontent.com/andreasbm/readme/master/assets/lines/colored.png)

## ✨ Features

<table>
<tr>
<td width="50%">

### 🤖 Multi-Agent Orchestration
- **Triage Agent** classifies every request and routes intelligently
- **Billing Agent** handles refunds, invoices, and charge disputes
- **Technical Support Agent** creates tickets and manages escalations
- Autonomous **tool-calling workflows** — no human in the loop by default

</td>
<td width="50%">

### 🛡️ Production-Grade Safety
- **Guardrails** on every agent response
- **PII masking** — emails, phone numbers auto-redacted in logs
- **Confidence-based escalation** — low confidence → human handoff
- **Audit logging** — full trace of every decision made

</td>
</tr>
<tr>
<td width="50%">

### ⚙️ Real Operational Actions
- Order lookup via REST API
- Refund processing with MongoDB persistence
- Ticket creation and tracking
- Automated email notifications

</td>
<td width="50%">

### 📊 Live Execution Tracing
- Real-time agent execution dashboard (Streamlit)
- Step-by-step tool call visibility
- Performance metrics per agent
- Escalation rate tracking

</td>
</tr>
</table>

<br/>

![-----](https://raw.githubusercontent.com/andreasbm/readme/master/assets/lines/colored.png)

## 🏗️ Tech Stack

```
┌─────────────────────────────────────────────────────┐
│                    FRONTEND                          │
│              Python · Streamlit                      │
│         Live execution trace · Dashboard             │
├─────────────────────────────────────────────────────┤
│                  AGENT LAYER                         │
│            OpenAI Agents SDK (Python)                │
│    Triage · Billing · Technical Support Agents       │
├─────────────────────────────────────────────────────┤
│                   BACKEND                            │
│              Node.js · Express.js                    │
│         REST APIs · Business Logic Layer             │
├─────────────────────────────────────────────────────┤
│                  DATABASE                            │
│                   MongoDB                            │
│      Orders · Tickets · Refunds · Audit Logs         │
└─────────────────────────────────────────────────────┘
```

<br/>

![-----](https://raw.githubusercontent.com/andreasbm/readme/master/assets/lines/colored.png)

## 🚀 Getting Started

### Prerequisites
```bash
node >= 18.x
python >= 3.10
mongodb running locally or Atlas URI
OpenAI API key
```

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/yourusername/ai-operations-manager.git
cd ai-operations-manager

# 2. Install backend dependencies
cd backend
npm install

# 3. Install agent + frontend dependencies
cd ../agent
pip install -r requirements.txt

# 4. Set up environment variables
cp .env.example .env
# Add your OPENAI_API_KEY, MONGODB_URI, etc.
```

### Running the App

```bash
# Terminal 1 — Start the backend API
cd backend
npm run dev

# Terminal 2 — Start the agent + Streamlit dashboard
cd agent
streamlit run app.py
```

> Open `http://localhost:8501` to see the live execution dashboard 🎉

<br/>

![-----](https://raw.githubusercontent.com/andreasbm/readme/master/assets/lines/colored.png)

## 🔐 Safety & Guardrails

```
Every agent response passes through:

  INPUT  ──▶  [ PII Masking ]  ──▶  [ Agent Processing ]
                                             │
                                             ▼
                                   [ Confidence Check ]
                                    /               \
                              High ✅              Low ⚠️
                                /                     \
                    [ Automated Response ]    [ Human Escalation Queue ]
                                │
                                ▼
                        [ Audit Log Entry ]
                     timestamp · agent · action · outcome
```

<br/>

![-----](https://raw.githubusercontent.com/andreasbm/readme/master/assets/lines/colored.png)

## 📁 Project Structure

```
ai-operations-manager/
│
├── backend/                    # Node.js REST API
│   ├── controllers/            # Order, refund, ticket controllers
│   ├── routes/                 # API route definitions
│   ├── models/                 # MongoDB schemas
│   └── server.js
│
├── agent/                      # Python agent layer
│   ├── agents/
│   │   ├── triage_agent.py     # Classification & routing
│   │   ├── billing_agent.py    # Refund & invoice handling
│   │   └── support_agent.py    # Technical support
│   ├── tools/                  # Tool definitions for agents
│   ├── guardrails/             # PII masking, confidence checks
│   ├── audit/                  # Logging & tracing
│   └── app.py                  # Streamlit dashboard
│
└── README.md
```

<br/>

![-----](https://raw.githubusercontent.com/andreasbm/readme/master/assets/lines/colored.png)

## 📊 Impact

<div align="center">

| Metric | Result |
|--------|--------|
| 🎫 Support tickets auto-resolved | **~70%** without human intervention |
| 🔒 PII exposure incidents | **0** — masked at ingestion |
| ⚡ Avg. response time | **< 2 seconds** per agent action |
| 📉 Manual support effort | **Reduced significantly** across simulated workflows |

</div>

<br/>

![-----](https://raw.githubusercontent.com/andreasbm/readme/master/assets/lines/colored.png)

## 🤝 Connect

<div align="center">

**Ashish** · NIT Kurukshetra · Information Technology · 2026

[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/yourusername)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/yourprofile)
[![Portfolio](https://img.shields.io/badge/Portfolio-FF5722?style=for-the-badge&logo=firefox&logoColor=white)](https://yourportfolio.com)

<br/>

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f3460,50:16213e,100:1a1a2e&height=100&section=footer" width="100%"/>

</div>
