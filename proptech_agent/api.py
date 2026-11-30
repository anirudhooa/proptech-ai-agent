"""FastAPI service exposing agent underwriting endpoints."""
from typing import List, Optional
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from proptech_agent.models import PropertyBrief, ComparableListing, InvestmentMemorandum
from proptech_agent.agent import RealEstateCopilotAgent

app = FastAPI(
    title="PropTech AI Underwriting Agent API",
    description="Automated real estate deal analysis, comp valuation, and memorandum synthesis service",
    version="0.1.0"
)

agent = RealEstateCopilotAgent()

class AnalysisRequest(BaseModel):
    property: PropertyBrief
    comps: Optional[List[ComparableListing]] = []

@app.get("/health")
def health_check():
    return {"status": "ok", "service": "proptech-ai-agent", "version": "0.1.0"}

@app.post("/api/v1/underwrite", response_model=InvestmentMemorandum)
def underwrite_deal(request: AnalysisRequest):
    try:
        memorandum = agent.analyze_deal(request.property, request.comps)
        return memorandum
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
