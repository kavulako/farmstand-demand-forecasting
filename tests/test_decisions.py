from src.decisions.engine import classify_tier, recommend_staffing, recommend_supply


def test_classify_tier_low():
    assert classify_tier(29) == "low_demand"


def test_classify_tier_medium():
    assert classify_tier(70) == "medium_demand"


def test_classify_tier_high():
    assert classify_tier(120) == "high"


def test_recommend_staffing_low():
    staffing = recommend_staffing(25)
    assert staffing["tier"] == "low_demand"
    assert staffing["volunteers"] == 2
    assert staffing["leads"] == 1
    assert staffing["total_staff"] == 3


def test_recommend_staffing_medium():
    staffing = recommend_staffing(80)
    assert staffing["tier"] == "medium_demand"
    assert staffing["volunteers"] == 4
    assert staffing["leads"] == 1
    assert staffing["total_staff"] == 5


def test_recommend_staffing_high():
    staffing = recommend_staffing(125)
    assert staffing["tier"] == "high"
    assert staffing["volunteers"] == 6
    assert staffing["leads"] == 2
    assert staffing["total_staff"] == 8


def test_recommend_supply_budget_and_headcount():
    supply = recommend_supply(predicted=125, upper_ci=100)
    assert supply["planning_headcount"] == 120
    assert supply["estimated_budget_usd"] == 1500.0
