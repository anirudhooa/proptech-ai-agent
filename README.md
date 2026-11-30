# 🏢 PropTech AI Underwriting Agent
[![CI Quality Gate](https://github.com/anirudhooa/proptech-ai-agent/actions/workflows/ci.yml/badge.svg)](https://github.com/anirudhooa/proptech-ai-agent/actions/workflows/ci.yml)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110+-009688.svg)](https://fastapi.tiangolo.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

An autonomous real estate underwriting and investment memorandum synthesis agent. Ingests property listings and briefs, performs institutional comp valuation and debt-service modeling, and outputs structured investment memos with risk factors and counter-offer recommendations.

---

## 🏛️ System Architecture

```text
[ Property Brief / Listing ]  +  [ Comps Data Feed ]
                 │
                 ▼
     ┌────────────────────────┐
     │  Valuation Engine      │ ──► Weighted Comps Fair Value
     │  (Pydantic / Decoupled)│ ──► Debt Service & Cap Rate
     └────────────────────────┘ ──► Cash-on-Cash & Deal Score (0-100)
                 │
                 ▼
     ┌────────────────────────┐
     │  Autonomous Agent Core │ ──► Automated Risk Factor Synthesis
     │  (Decision Protocol)   │ ──► Value-Add Opportunity Engine
     └────────────────────────┘ ──► BUY / PASS / COUNTER Recommendation
                 │
                 ▼
  [ Structured Investment Memorandum ]
  (FastAPI REST Endpoints & CLI Interface)
```

---

## ⚡ Key Capabilities

- **Institutional Underwriting**: Computes Effective Gross Income (EGI), Net Operating Income (NOI), Debt Service Coverage Ratio (DSCR), Cap Rate, and Cash-on-Cash yields.
- **Weighted Comps Valuation**: Multi-variable distance and time-decay algorithm calculating true market asset value.
- **Autonomous Decision Synthesis**: Evaluates underwriting thresholds to classify deals as `BUY`, `COUNTER_OFFER`, or `PASS` with target purchase numbers.
- **Dual Interface**: Production-ready **FastAPI** REST endpoints (`POST /api/v1/underwrite`) plus standalone CLI runner.

---

## 🚀 Quickstart

### 1. Installation

```bash
git clone https://github.com/anirudhooa/proptech-ai-agent.git
cd proptech-ai-agent
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

### 2. Run the Autonomous Agent (CLI)

```bash
python3 -m proptech_agent.agent
```

### 3. Launch the FastAPI Server

```bash
uvicorn proptech_agent.api:app --reload --port 8000
```
Interactive Swagger docs available at: `http://localhost:8000/docs`

---

## 🧪 Testing & Verification

The test suite exercises the valuation mathematics, agent decision bounds, and API endpoints:

```bash
pytest -v
```

---

## 📄 License
MIT © J Anirudh Reddy
