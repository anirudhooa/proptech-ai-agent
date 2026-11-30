"""Data models for property briefs, comps, financial metrics, and investment memorandums."""
from typing import List, Optional
from pydantic import BaseModel, Field

class PropertyBrief(BaseModel):
    id: str = Field(..., description="Unique property reference ID")
    title: str = Field(..., description="Listing title")
    address: str = Field(..., description="Property address / location")
    property_type: str = Field("multifamily", description="e.g. multifamily, single-family, commercial")
    asking_price: float = Field(..., gt=0, description="Asking price in USD")
    square_feet: float = Field(..., gt=0, description="Total rentable square feet")
    units: int = Field(1, ge=1, description="Number of residential/commercial units")
    current_gross_monthly_rent: float = Field(..., ge=0, description="Current monthly gross rent collected")
    estimated_rehab_cost: float = Field(0.0, ge=0, description="Estimated capital improvement / repair budget")
    property_tax_annual: Optional[float] = Field(None, description="Annual property tax")
    insurance_annual: Optional[float] = Field(None, description="Annual property hazard insurance")
    operating_expense_ratio: float = Field(0.35, ge=0.10, le=0.70, description="Operating expense ratio assumption")

class ComparableListing(BaseModel):
    address: str
    sale_price: float
    square_feet: float
    distance_miles: float
    sold_months_ago: int
    price_per_sqft: Optional[float] = None

class FinancialUnderwriting(BaseModel):
    gross_scheduled_income_annual: float
    effective_gross_income_annual: float
    operating_expenses_annual: float
    net_operating_income: float
    cap_rate_percentage: float
    debt_service_annual: float
    cash_flow_annual: float
    cash_on_cash_return_percentage: float
    estimated_fair_market_value: float
    valuation_spread_percentage: float
    deal_score: int  # 0 to 100

class InvestmentMemorandum(BaseModel):
    property_id: str
    property_title: str
    address: str
    executive_summary: str
    financials: FinancialUnderwriting
    recommendation: str  # BUY, PASS, COUNTER_OFFER
    risk_factors: List[str]
    value_add_opportunities: List[str]
    suggested_target_offer: float
