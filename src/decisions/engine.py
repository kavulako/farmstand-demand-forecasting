from src.config import STAFFING_THRESHOLDS, VOLUNTEER_MAP, SPEND_PER_STUDENT, SUPPLY_BUFFER


def classify_tier(predicted: int) -> str:
    for tier, (lo, hi) in STAFFING_THRESHOLDS.items():
        if lo <= predicted < hi:
            return tier
    return "high"


def recommend_staffing(predicted: int) -> dict:
    tier = classify_tier(predicted)
    plan = VOLUNTEER_MAP[tier].copy()
    plan["tier"] = tier
    plan["total_staff"] = plan["volunteers"] + plan["leads"]
    return plan


def recommend_supply(predicted: int, upper_ci: int) -> dict:
    planning_count = round(upper_ci * SUPPLY_BUFFER)
    estimated_budget = round(planning_count * SPEND_PER_STUDENT, 2)

    return {
        "planning_headcount": planning_count,
        "estimated_budget_usd": estimated_budget,
    }
