---
title: Email Triggering AI Bot
emoji: 📧
colorFrom: blue
colorTo: green
sdk: docker
app_port: 7860
tags:
  - openenv
pinned: false
---

# 📧 OpenEnv — Email Triage Environment

## Overview & Motivation
Email triage is one of the most time-consuming tasks in enterprise workflows. Support teams, operations, and customer success teams spend hours manually reading, classifying, and responding to emails. This environment simulates that exact real-world task — enabling AI agents to learn how to triage emails accurately and efficiently.

This is a fully compliant **OpenEnv** environment built for the Scaler Hackathon.

---

## 🔁 OpenEnv Interface

| Method | Description |
|---|---|
| `reset()` | Returns initial `Observation` with a random email task |
| `step(action)` | Takes an `Action`, returns `(Observation, Reward, done, info)` |
| `state()` | Returns current task ID and step count |

---

## 👁️ Observation Space

```python
Observation:
  email:
    id: str
    subject: str
    body: str
  step_count: int
```

---

## 🎮 Action Space

```python
Action:
  category: str        # bug | billing | feature | spam
  priority: str        # low | medium | high
  extracted_entities:  # {"keywords": ["list", "of", "entities"]}
    keywords: list
  response: str        # Natural language reply (15+ meaningful words)
```

---

## 🏆 Reward Function

Rewards partial progress — not binary win/lose:

| Component | Weight | Criteria |
|---|---|---|
| Category classification | 40% | Exact match with expected category |
| Priority assignment | 20% | Exact match with expected priority |
| Entity extraction | 20% | Keyword overlap with expected entities |
| Response quality | 20% | Length (15+ words) + relevance to email |

---

## 📋 Tasks

| ID | Difficulty | Description | Expected Category | Expected Priority |
|---|---|---|---|---|
| easy_1 | Easy | App crash on login | bug | high |
| medium_1 | Medium | Double charge refund request | billing | high |
| hard_1 | Hard | Feature suggestion with multiple entities | feature | medium |

---

## 📊 Baseline Scores

Baseline run using `gpt-3.5-turbo` via OpenAI API (seed=42):

| Task | Score |
|---|---|
| easy_1 | 0.80 |
| medium_1 | 0.90 |
| hard_1 | 0.70 |
| **Average** | **0.80** |

---

## 🚀 Setup & Usage

### Local

```bash
git clone https://github.com/Rosh-h/email-triggering-ai-bot
cd email-triggering-ai-bot/openenv-email-triage

pip install -r requirements.txt

# Run Streamlit UI
streamlit run app.py

# Run baseline (requires OpenAI API key)
export OPENAI_API_KEY=your_key_here
python baseline.py
```

### Docker

```bash
docker build -t email-triage-env .
docker run -p 7860:7860 -e OPENAI_API_KEY=your_key email-triage-env
```

### Validate with OpenEnv

```bash
openenv validate .
```

---

## 📁 Project Structure

```
openenv-email-triage/
├── env/
│   ├── __init__.py
│   ├── environment.py   # Core OpenEnv interface
│   ├── models.py        # Pydantic models
│   ├── tasks.py         # 3 tasks (easy/medium/hard)
│   └── graders.py       # Deterministic reward graders
├── app.py               # Streamlit UI
├── baseline.py          # OpenAI API baseline script
├── Dockerfile
├── requirements.txt
└── openenv.yaml
```