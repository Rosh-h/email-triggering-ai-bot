# 📧 OpenEnv Email Triage Environment

## Overview
This environment simulates a real-world email triage workflow where an AI agent must:

- Classify emails
- Assign priority
- Extract structured entities
- Generate responses


---
title: Email Triggering AI Bot
emoji: 📧
colorFrom: blue
colorTo: green
sdk: docker
app_port: 7860
pinned: false
---
## Why this matters
This mirrors real enterprise workflows in:
- Customer support automation
- Internal ticketing systems
- AI copilots

## Action Space
- category: bug / billing / feature / spam
- priority: low / medium / high
- extracted_entities: structured JSON
- response: natural language reply

## Observation Space
- email subject + body
- step count

## Tasks
| Difficulty | Description |
|----------|------------|
| Easy | Basic classification |
| Medium | Classification + entity extraction |
| Hard | Multi-entity reasoning + response |

## Reward Function
- Category correctness (40%)
- Priority (20%)
- Entity extraction (20%)
- Response quality (20%)

## Setup

```bash
git clone <repo>
cd openenv-email-triage
pip install -r requirements.txt