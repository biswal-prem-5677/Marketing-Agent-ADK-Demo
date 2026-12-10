<p align="center"><img src="https://raw.githubusercontent.com/biswal-prem-5677/Marketing-Agent-ADK-Demo/main/assets/banner.svg" alt="Marketing Agent · ADK" width="100%"/></p>

<div align="center">

# 📣 Marketing Agent: Google ADK Demo

**A multi-agent marketing assistant built with Google's Agent Development Kit.**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Google ADK](https://img.shields.io/badge/Google%20ADK-4285F4?style=for-the-badge&logo=google&logoColor=white)
![Gemini](https://img.shields.io/badge/Gemini-2.5%20Flash-8E75B2?style=for-the-badge)
![License: MIT](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

</div>

---

## Overview

Given a new product idea, this demo coordinates specialised agents to produce marketing groundwork. It is a compact example of **sequential multi-agent orchestration** with Google ADK.

| Agent | Type | Role |
| :-- | :-- | :-- |
| `MarketingCampaignAssistant` | `SequentialAgent` | Orchestrates the campaign workflow |
| `MarketResearcher` | `LlmAgent` + `google_search` | Researches audience, market size, competitors and trends, then writes a market-research summary |

**Current status:** the research stage is implemented. The orchestrator is designed to be extended with messaging, ad-copy and visual-concept agents.

## Quick start

```bash
git clone https://github.com/biswal-prem-5677/Marketing-Agent-ADK-Demo.git
cd Marketing-Agent-ADK-Demo
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_gemini_api_key
# Optional: override the default model (gemini-2.5-flash)
GOOGLE_GENAI_MODEL=gemini-2.5-flash
```

Run the agent with the ADK developer UI or in the terminal:

```bash
adk web                               # interactive web UI
adk run marketing_campaign_agent      # terminal chat
```

Then describe a product idea, for example: *"A solar-powered backpack for urban commuters."*

## Project structure

```text
Marketing-Agent-ADK-Demo/
├── marketing_campaign_agent/
│   ├── __init__.py
│   ├── agent.py          # Agent definitions and root_agent
│   └── instructions.py   # Prompts for each agent
├── requirements.txt
└── README.md
```

## Roadmap

- [ ] Messaging and positioning agent
- [ ] Ad-copy agent
- [ ] Visual-concept agent
- [ ] Final campaign-brief assembly

## Author

Built by **[Priyabrata Biswal](https://github.com/biswal-prem-5677)**. See also [google-adk-learning](https://github.com/biswal-prem-5677/google-adk-learning).
