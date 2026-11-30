"""Unit tests for the autonomous agent workflow."""
import pytest
from proptech_agent.models import PropertyBrief, ComparableListing
from proptech_agent.agent import RealEstateCopilotAgent

def test_agent_generates_complete_memorandum():
    agent = RealEstateCopilotAgent()
    brief = PropertyBrief(
        id="PROP-999",
        title="Downtown Quadplex",
        address="550 Brickell Ave, Miami, FL",
        asking_price=900000.0,
        square_feet=4200.0,
        units=4,
        current_gross_monthly_rent=8500.0,
        estimated_rehab_cost=25000.0
    )
    memo = agent.analyze_deal(brief)
    assert memo.property_id == "PROP-999"
    assert memo.recommendation in ["BUY", "COUNTER_OFFER", "PASS"]
    assert len(memo.risk_factors) >= 1
    assert len(memo.value_add_opportunities) >= 1
    assert memo.suggested_target_offer > 0
    assert "Miami, FL" in memo.executive_summary
