"""Autonomous Agent orchestrating deal intake, underwriting, and memorandum synthesis."""
from typing import List, Optional
from proptech_agent.models import PropertyBrief, ComparableListing, InvestmentMemorandum
from proptech_agent.valuation_engine import underwrite_property

class RealEstateCopilotAgent:
    """Agent that ingests property listings, conducts comps underwriting, and produces structured memorandums."""

    def __init__(self, agent_name: str = "PropTech-Sentinel-v1"):
        self.agent_name = agent_name

    def analyze_deal(self, brief: PropertyBrief, comps: Optional[List[ComparableListing]] = None) -> InvestmentMemorandum:
        """Execute autonomous analysis pipeline."""
        comps = comps or []
        underwriting = underwrite_property(brief, comps)

        # Recommendation logic
        if underwriting.deal_score >= 70:
            rec = "BUY"
            target_offer = brief.asking_price * 0.96
        elif underwriting.deal_score >= 45:
            rec = "COUNTER_OFFER"
            target_offer = brief.asking_price * 0.88
        else:
            rec = "PASS"
            target_offer = brief.asking_price * 0.75

        # Automated risk synthesis
        risks = []
        if underwriting.cap_rate_percentage < 6.0:
            risks.append(f"Cap rate of {underwriting.cap_rate_percentage}% is below target market hurdle rate (6.5%).")
        if underwriting.cash_on_cash_return_percentage < 5.0:
            risks.append(f"Compressed cash-on-cash yield ({underwriting.cash_on_cash_return_percentage}%) leaves minimal debt coverage cushion.")
        if brief.estimated_rehab_cost > brief.asking_price * 0.15:
            risks.append(f"High capex exposure: Rehab budget is {round(brief.estimated_rehab_cost / brief.asking_price * 100, 1)}% of acquisition price.")
        if not risks:
            risks.append("Low immediate downside risk; debt service coverage ratio (DSCR) remains healthy.")

        # Value add synthesis
        value_adds = [
            f"Renovate {brief.units} unit(s) to capture post-rehab rent premiums.",
            "Implement utility RUBS (Ratio Utility Billing System) to reduce operational leakage.",
            "Introduce storage/parking ancillary fees to boost net operating income."
        ]

        summary = (
            f"Underwritten {brief.property_type} asset at {brief.address} with {brief.units} units. "
            f"Current NOI of ${underwriting.net_operating_income:,.2f} delivers an entry Cap Rate of "
            f"{underwriting.cap_rate_percentage}% and Cash-on-Cash yield of {underwriting.cash_on_cash_return_percentage}%. "
            f"Agent recommendation is {rec} with an aggressive target acquisition offer of ${target_offer:,.2f}."
        )

        return InvestmentMemorandum(
            property_id=brief.id,
            property_title=brief.title,
            address=brief.address,
            executive_summary=summary,
            financials=underwriting,
            recommendation=rec,
            risk_factors=risks,
            value_add_opportunities=value_adds,
            suggested_target_offer=round(target_offer, 2)
        )

def main():
    """CLI entrypoint."""
    brief = PropertyBrief(
        id="PROP-101",
        title="Biscayne Blvd 6-Plex",
        address="1420 Biscayne Blvd, Miami, FL",
        property_type="multifamily",
        asking_price=1250000.0,
        square_feet=6400.0,
        units=6,
        current_gross_monthly_rent=11500.0,
        estimated_rehab_cost=45000.0
    )
    agent = RealEstateCopilotAgent()
    memo = agent.analyze_deal(brief)
    print("=== INVESTMENT MEMORANDUM ===")
    print(memo.model_dump_json(indent=2))

if __name__ == "__main__":
    main()
