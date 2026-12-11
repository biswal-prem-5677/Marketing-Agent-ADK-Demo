"""Structural tests: no network or API key needed.

They guarantee that the pipeline is wired in the right order and that every ``{placeholder}``
an agent reads is produced by an agent that runs before it.
"""
import re

import pytest

from marketing_campaign_agent import agent as a

ORDER = [
    "MarketResearcher",
    "MessagingStrategist",
    "AdCopywriter",
    "VisualConceptDesigner",
    "CampaignBriefCompiler",
]


def test_root_agent_is_the_sequential_orchestrator():
    assert a.root_agent is a.campaign_orchestrator
    assert a.root_agent.name == "MarketingCampaignAssistant"


def test_stage_order():
    assert [s.name for s in a.root_agent.sub_agents] == ORDER


def test_every_stage_writes_a_unique_output_key():
    keys = [s.output_key for s in a.root_agent.sub_agents]
    assert all(keys) and len(keys) == len(set(keys))


def test_only_researcher_uses_search():
    for s in a.root_agent.sub_agents:
        assert bool(s.tools) == (s.name == "MarketResearcher")


@pytest.mark.parametrize("idx", range(len(ORDER)))
def test_placeholders_come_from_earlier_stages(idx):
    stages = a.root_agent.sub_agents
    produced_before = {s.output_key for s in stages[:idx]}
    needed = set(re.findall(r"{(\w+)}", stages[idx].instruction))
    assert needed <= produced_before, f"{stages[idx].name} reads {needed - produced_before} before it exists"


def test_final_stage_uses_all_previous_outputs():
    stages = a.root_agent.sub_agents
    needed = set(re.findall(r"{(\w+)}", stages[-1].instruction))
    assert needed == {s.output_key for s in stages[:-1]}
