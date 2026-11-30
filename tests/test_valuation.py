"""Unit tests for valuation and underwriting mathematics."""
import pytest
from proptech_agent.models import PropertyBrief, ComparableListing
from proptech_agent.valuation_engine import calculate_comps_fair_value, underwrite_property

def test_comps_valuation():
    comps = [
        ComparableListing(address="100 Main St", sale_price=500000.0, square_feet=2000.0, distance_miles=0.2, sold_months_ago=1),
        ComparableListing(address="102 Main St", sale_price=600000.0, square_feet=2000.0, distance_miles=0.5, sold_months_ago=3)
    ]
    # Comps are $250/sqft and $300/sqft
    target_sqft = 2000.0
    val = calculate_comps_fair_value(comps, target_sqft)
    assert 500000.0 <= val <= 600000.0

def test_underwrite_healthy_multifamily():
    brief = PropertyBrief(
        id="P-01",
        title="Duplex",
        address="742 Evergreen Terrace",
        asking_price=300000.0,
        square_feet=2400.0,
        units=2,
        current_gross_monthly_rent=3200.0,
        estimated_rehab_cost=10000.0
    )
    res = underwrite_property(brief)
    assert res.gross_scheduled_income_annual == 38400.0
    assert res.effective_gross_income_annual == 36480.0
    assert res.net_operating_income > 0
    assert res.cap_rate_percentage > 6.0
    assert res.deal_score >= 50
