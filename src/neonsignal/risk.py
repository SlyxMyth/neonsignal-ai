
def evaluate_token_risk(
    liquidity_usd: float,
    top10_holder_pct: float,
    mint_authority_enabled: bool,
    freeze_authority_enabled: bool,
) -> dict:
    """Evaluate basic token risk indicators."""

    if liquidity_usd < 0:
        raise ValueError("Liquidity cannot be negative")

    if not 0 <= top10_holder_pct <= 100:
        raise ValueError("Holder concentration must be 0-100")

    reasons = []

    if liquidity_usd < 10000:
        reasons.append("Low liquidity")

    if top10_holder_pct > 50:
        reasons.append("High holder concentration")

    if mint_authority_enabled:
        reasons.append("Mint authority enabled")

    if freeze_authority_enabled:
        reasons.append("Freeze authority enabled")

    if len(reasons) >= 3:
        level = "HIGH"
    elif len(reasons) >= 1:
        level = "MODERATE"
    else:
        level = "LOW"

    return {
        "risk_level": level,
        "reasons": reasons,
        "automated_trade_allowed": False,
    }
