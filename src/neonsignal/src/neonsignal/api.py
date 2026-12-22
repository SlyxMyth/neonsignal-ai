
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from neonsignal.risk import evaluate_token_risk

app = FastAPI(
    title="NeonSignal AI",
    description="Open-source risk analysis API",
    version="0.1.0",
)


class TokenRiskRequest(BaseModel):
    liquidity_usd: float = Field(ge=0)
    top10_holder_pct: float = Field(ge=0, le=100)
    mint_authority_enabled: bool
    freeze_authority_enabled: bool


@app.get("/")
def health_check():
    return {
        "project": "NeonSignal AI",
        "status": "online",
    }


@app.post("/analyze")
def analyze_token(request: TokenRiskRequest):
    try:
        return evaluate_token_risk(
            liquidity_usd=request.liquidity_usd,
            top10_holder_pct=request.top10_holder_pct,
            mint_authority_enabled=request.mint_authority_enabled,
            freeze_authority_enabled=request.freeze_authority_enabled,
        )
    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error),
        )
