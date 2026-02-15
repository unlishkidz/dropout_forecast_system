from src.validator import Validator
from src.risk_calculator import RiskCalculator

class ForecastService:

    @staticmethod
    def forecast(student):
        Validator.validate_attendance(student.attendance_rate)
        Validator.validate_grade(student.average_grade)
        Validator.validate_behavior(student.behavior_incidents)

        return RiskCalculator.calculate_risk(
            student.attendance_rate,
            student.average_grade,
            student.behavior_incidents
        )
