from datetime import date
from pathlib import Path
from investment_ai.config.settings import REPORTS_DIR
from investment_ai.schemas.portfolio import PortfolioSnapshot
from investment_ai.schemas.recommendation import FundingItem, Recommendation


def _format_funding_item(item: FundingItem) -> str:
    match item.source:
        case "monthly_budget":
            return f"${item.amount_usd:,.0f} from monthly budget"
        case "trim_position":
            label = f"trim {item.ticker}" if item.ticker else "trim position"
            return f"${item.amount_usd:,.0f} {label}"
        case "sell_position":
            label = f"sell {item.ticker}" if item.ticker else "sell position"
            return f"${item.amount_usd:,.0f} {label}"
        case "cash":
            return f"${item.amount_usd:,.0f} from cash"
        case _:
            return f"${item.amount_usd:,.0f} {item.source}"


def generate_daily_report(
    snapshot: PortfolioSnapshot,
    recommendations: list[Recommendation],
    output_path: Path | None = None,
) -> Path:
    today = date.today().isoformat()
    if output_path is None:
        REPORTS_DIR.mkdir(exist_ok=True)
        output_path = REPORTS_DIR / f"daily_report_{today}.md"

    total_value = snapshot.cash_usd + sum(p.market_value_usd for p in snapshot.positions)

    lines: list[str] = [
        "# Daily Investment AI Report",
        f"Date: {today}",
        "",
        "## Portfolio Summary",
        f"Cash: ${snapshot.cash_usd:,.0f}",
        f"Monthly budget available: ${snapshot.monthly_budget_available_usd:,.0f}",
        f"Total portfolio value: ${total_value:,.0f}",
        "",
        "## Opportunities Checked",
        f"- {len(recommendations)} recommendation(s) generated",
        "",
    ]

    for i, rec in enumerate(recommendations, 1):
        lines += [
            f"## Recommendation #{i} — {rec.ticker}",
            "",
            f"Action: {rec.final_action}",
            f"Amount: ${rec.amount_usd:,.0f}",
            f"Confidence: {rec.confidence}/100",
            f"Risk: {rec.risk_level}",
            f"Time horizon: {rec.time_horizon}",
            "",
            "Funding:",
        ]
        for item in rec.funding_plan:
            lines.append(f"- {_format_funding_item(item)}")
        lines += [
            "",
            f"Why: {rec.main_reason}",
            "",
            f"Why not: {rec.why_not}",
            "",
            f"Main risk: {rec.main_risk}",
            "",
            f"Portfolio impact: {rec.portfolio_impact_summary}",
            "",
            "Review dates:",
        ]
        for rd in rec.review_dates:
            lines.append(f"- {rd}")
        lines += [
            "",
            f"Required action: {rec.user_required_action}",
            "",
        ]

    output_path.write_text("\n".join(lines), encoding="utf-8")
    return output_path
