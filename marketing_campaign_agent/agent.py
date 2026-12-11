"""Marketing campaign assistant built with Google ADK.

Pipeline (SequentialAgent). Each stage writes its result into session state under
``output_key`` and later stages read it through ``{key}`` placeholders in their instructions:

    MarketResearcher -> MessagingStrategist -> AdCopywriter -> VisualConceptDesigner -> CampaignBriefCompiler
"""
import os

try:
    from dotenv import load_dotenv

    load_dotenv()
except ImportError:  # python-dotenv is optional; the API key may come from the environment
    pass

MODEL_NAME = os.environ.get("GOOGLE_GENAI_MODEL", "gemini-2.5-flash")

from google.adk.agents import LlmAgent, SequentialAgent
from google.adk.tools import google_search

from marketing_campaign_agent.instructions import (
    AD_COPY_INSTRUCTION,
    CAMPAIGN_BRIEF_INSTRUCTION,
    CAMPAIGN_ORCHESTRATOR_INSTRUCTION,
    MARKET_RESEARCH_INSTRUCTION,
    MESSAGING_STRATEGY_INSTRUCTION,
    VISUAL_CONCEPT_INSTRUCTION,
)

market_research_agent = LlmAgent(
    name="MarketResearcher",
    model=MODEL_NAME,
    instruction=MARKET_RESEARCH_INSTRUCTION,
    tools=[google_search],
    output_key="market_research_summary",
)

messaging_strategy_agent = LlmAgent(
    name="MessagingStrategist",
    model=MODEL_NAME,
    instruction=MESSAGING_STRATEGY_INSTRUCTION,
    output_key="messaging_strategy",
)

ad_copy_agent = LlmAgent(
    name="AdCopywriter",
    model=MODEL_NAME,
    instruction=AD_COPY_INSTRUCTION,
    output_key="ad_copy",
)

visual_concept_agent = LlmAgent(
    name="VisualConceptDesigner",
    model=MODEL_NAME,
    instruction=VISUAL_CONCEPT_INSTRUCTION,
    output_key="visual_concepts",
)

brief_compiler_agent = LlmAgent(
    name="CampaignBriefCompiler",
    model=MODEL_NAME,
    instruction=CAMPAIGN_BRIEF_INSTRUCTION,
    output_key="campaign_brief",
)

campaign_orchestrator = SequentialAgent(
    name="MarketingCampaignAssistant",
    description=CAMPAIGN_ORCHESTRATOR_INSTRUCTION,
    sub_agents=[
        market_research_agent,
        messaging_strategy_agent,
        ad_copy_agent,
        visual_concept_agent,
        brief_compiler_agent,
    ],
)

root_agent = campaign_orchestrator
