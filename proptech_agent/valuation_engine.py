"""Deterministic financial underwriting and valuation engine."""
from typing import List
from proptech_agent.models import PropertyBrief, ComparableListing, FinancialUnderwriting

def calculate_comps_fair_value(comps: List[ComparableListing], target_sqft: float) -> float:
    """Calculate weighted average fair market value based on recent comps."""
    if not comps:
        return 0.0

    weighted_prices = []
    total_weights = 0.0

    for c in comps:
        pps = c.sale_price / c.square_feet if c.square_feet > 0 else 0.0
        # Weight decays with distance and time sold
        weight = 1.0 / (1.0 + c.distance_miles * 0.5 + c.sold_months_ago * 0.1)
        weighted_prices.append(pps * weight)
        total_weights += weight

    if total_weights == 0:
        return 0.0

    avg_pps = sum(weighted_prices) / total_weights
    return round(avg_pps * target_sqft, 2)

def underwrite_property(brief: PropertyBrief, comps: List[ComparableListing] = None) -> FinancialUnderwriting:
    """Run institutional underwriting calculations."""
    gross_annual = brief.current_gross_monthly_rent * 12
    # 5% economic vacancy reserve
    vacancy_loss = gross_annual * 0.05
    effective_gross_income = gross_annual - vacancy_loss

    # Calculate operating expenses
    if brief.property_tax_annual is not None and brief.insurance_annual is not None:
        other_maintenance = effective_gross_income * 0.15
        operating_expenses = brief.property_tax_annual + brief.insurance_annual + other_maintenance
    else:
        operating_expenses = effective_gross_income * brief.operating_expense_ratio

    net_operating_income = max(0.0, effective_gross_income - operating_expenses)

    # Capitalization rate based on acquisition cost
    total_basis = brief.asking_price + brief.estimated_rehab_cost
    cap_rate = (net_operating_income / total_basis * 100.0) if total_basis > 0 else 0.0

    # Debt financing assumptions (75% LTV, 6.5% interest, 30-year amortization)
    loan_amount = brief.asking_price * 0.75
    monthly_rate = 0.065 / 12
    n_payments = 360
    if loan_amount > 0 and monthly_rate > 0:
        monthly_debt = loan_amount * (monthly_rate * (1 + monthly_rate) ** n_payments) / (((1 + monthly_rate) ** n_payments) - 1)
        annual_debt_service = monthly_debt * 12
    else:
        annual_debt_service = 0.0

    annual_cash_flow = net_operating_income - annual_debt_service
    initial_equity = (brief.asking_price * 0.25) + brief.estimated_rehab_cost
    cash_on_cash = (annual_cash_flow / initial_equity * 100.0) if initial_equity > 0 else 0.0

    # Valuation spread vs market comps
    if comps:
        fair_market_value = calculate_comps_fair_value(comps, brief.square_feet)
    else:
        # Default income capitalization valuation at market 7% cap
        fair_market_value = net_operating_income / 0.07 if net_operating_income > 0 else brief.asking_price

    spread_pct = ((fair_market_value - brief.asking_price) / brief.asking_price * 100.0) if brief.asking_price > 0 else 0.0

    # Deal score algorithm (0 - 100)
    score = 50
    if cap_rate >= 7.5:
        score += 20
    elif cap_rate >= 6.0:
        score += 10
    else:
        score -= 15

    if cash_on_cash >= 10.0:
        score += 20
    elif cash_on_cash >= 6.0:
        score += 10
    else:
        score -= 10

    if spread_pct > 10.0:
        score += 10
    elif spread_pct < -5.0:
        score -= 15

    score = max(0, min(100, int(score)))

    return FinancialUnderwriting(
        gross_scheduled_income_annual=round(gross_annual, 2),
        effective_gross_income_annual=round(effective_gross_income, 2),
        operating_expenses_annual=round(operating_expenses, 2),
        net_operating_income=round(net_operating_income, 2),
        cap_rate_percentage=round(cap_rate, 2),
        debt_service_annual=round(annual_debt_service, 2),
        cash_flow_annual=round(annual_cash_flow, 2),
        cash_on_cash_return_percentage=round(cash_on_cash, 2),
        estimated_fair_market_value=round(fair_market_value, 2),
        valuation_spread_percentage=round(spread_pct, 2),
        deal_score=score
    )
