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
| `MarketingCampaignAssistant` | `SequentialAgent` | Runs the five stages below in order |
| `MarketResearcher` | `LlmAgent` + `google_search` | Audience, market size, competitors and trends |
| `MessagingStrategist` | `LlmAgent` | Positioning, value propositions, key messages, tone of voice |
| `AdCopywriter` | `LlmAgent` | Three variants for each of social, search and email |
| `VisualConceptDesigner` | `LlmAgent` | Three visual concepts with palettes and text-to-image prompts |
| `CampaignBriefCompiler` | `LlmAgent` | Assembles the final campaign brief in Markdown |

Stages share data through ADK session state: each agent saves its result under an `output_key`, and later agents read it through `{placeholders}` in their instructions.

**Status:** the full five-stage pipeline is implemented. Its wiring is covered by automated tests (stage order, unique output keys, and every placeholder being produced by an earlier stage). The quality of the generated text depends on the Gemini model and has not been benchmarked.

## Quick start

```bash
git clone https://github.com/biswal-prem-5677/Marketing-Agent-ADK-Demo.git
cd Marketing-Agent-ADK-Demo
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and add your key (the file is git-ignored, never commit it):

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

## Run the tests

```bash
pytest
```

The tests need no network access or API key.

## Project structure

```text
Marketing-Agent-ADK-Demo/
├── marketing_campaign_agent/
│   ├── agent.py          # Five agents and the SequentialAgent root
│   └── instructions.py   # Prompts for each stage
├── tests/test_pipeline.py
├── .env.example
├── requirements.txt
└── README.md
```

## Notes

- `SequentialAgent` is marked deprecated in recent ADK releases in favour of `Workflow`. It still works today; migrating is the next maintenance step.
- Keep API keys out of version control. Use `.env` locally and a secret manager when deploying.

## Author

Built by **[Priyabrata Biswal](https://github.com/biswal-prem-5677)**. See also [google-adk-learning](https://github.com/biswal-prem-5677/google-adk-learning).
