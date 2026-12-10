"""Hours and dollars. Exact decimal arithmetic, one formula, shown next to every number.

hours/month   = monthly_rate x minutes_per_occurrence / 60 x automation_share
dollars/month = hours/month (rounded to 0.1 h) x $85
The total is the sum of the rounded rows, so the dashboard's column always adds up.
"""
from decimal import ROUND_HALF_UP, Decimal

from . import config

_HOURS_Q = Decimal("0.1")
_DOLLARS_Q = Decimal("1")


def _dec(value) -> Decimal:
    return Decimal(str(value))


def score_process(proc: dict) -> dict:
    rate = _dec(proc["metrics"]["monthly_rate"])
    minutes = _dec(proc["minutes_per_occurrence"])
    share = _dec(proc["automation_share"])
    hours = (rate * minutes / Decimal(60) * share).quantize(_HOURS_Q, ROUND_HALF_UP)
    dollars = (hours * config.HOURLY_RATE_USD).quantize(_DOLLARS_Q, ROUND_HALF_UP)
    formula = (f"{rate.normalize():f} occurrences/mo x {minutes.normalize():f} min "
               f"x {(share * 100).normalize():f}% automatable = {hours} h/mo "
               f"x ${config.HOURLY_RATE_USD}/h = ${dollars}/mo")
    return {"process_id": proc["process_id"], "name": proc["name"],
            "occurrences": proc["metrics"]["occurrences"], "support": proc.get("support", 1.0),
            "hours_month": str(hours), "dollars_month": str(dollars), "formula": formula}


def draft_rule_text() -> str:
    return (f"Top {config.MAX_DRAFTS} opportunities by observed $/month among those with at least "
            f"{config.DRAFT_MIN_OCCURRENCES} observed occurrences and a grouping the other consolidation runs "
            f"reproduce at least {config.MIN_SUPPORT_TO_DRAFT:.0%} of")


def rank_opportunities(processes: list[dict]) -> list[dict]:
    """Rank by observed $/month; mark the ones the draft rule selects (see config)."""
    scored = [score_process(p) for p in processes]
    ordered = sorted(scored, key=lambda s: (-Decimal(s["dollars_month"]), s["name"]))
    total = sum((Decimal(s["dollars_month"]) for s in ordered), Decimal(0))
    drafted = 0
    running = Decimal(0)
    ranked = []
    for rank, item in enumerate(ordered, start=1):
        eligible = (item["occurrences"] >= config.DRAFT_MIN_OCCURRENCES
                    and item["support"] >= config.MIN_SUPPORT_TO_DRAFT)
        draft = eligible and drafted < config.MAX_DRAFTS
        drafted += int(draft)
        running += Decimal(item["dollars_month"])
        ranked.append({**item, "rank": rank, "draft_eligible": eligible, "draft_artifact": draft,
                       "running_dollars_month": str(running),
                       "share_of_total_pct": _pct(Decimal(item["dollars_month"]), total),
                       "running_share_pct": _pct(running, total)})
    return ranked


def _pct(part: Decimal, whole: Decimal) -> str:
    if not whole:
        return "0"
    return str((part / whole * 100).quantize(Decimal("1"), ROUND_HALF_UP))


def totals(opportunities: list[dict]) -> dict:
    hours = sum((Decimal(o["hours_month"]) for o in opportunities), Decimal(0))
    dollars = sum((Decimal(o["dollars_month"]) for o in opportunities), Decimal(0))
    return {"hours_month": str(hours), "dollars_month": str(dollars),
            "hourly_rate_usd": str(config.HOURLY_RATE_USD), "draft_rule": draft_rule_text(),
            "min_support_to_draft": config.MIN_SUPPORT_TO_DRAFT}
