from src.student import Student
from src.forecast_service import ForecastService

def test_forecast():
    s = Student("Jane", 70, 72, 4)
    risk = ForecastService.forecast(s)
    assert risk in ["High Risk", "Medium Risk", "Low Risk"]
