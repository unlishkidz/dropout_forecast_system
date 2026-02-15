from src.risk_calculator import RiskCalculator

def test_high_risk():
    result = RiskCalculator.calculate_risk(60, 60, 6)
    assert result == "High Risk"

def test_medium_risk():
    result = RiskCalculator.calculate_risk(80, 78, 3)
    assert result == "Medium Risk"

def test_low_risk():
    result = RiskCalculator.calculate_risk(95, 90, 0)
    assert result == "Low Risk"
