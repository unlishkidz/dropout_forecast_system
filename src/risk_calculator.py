class RiskCalculator:

    @staticmethod
    def calculate_risk(attendance, grade, behavior):
        risk_score = 0

        if attendance < 75:
            risk_score += 2
        elif attendance < 85:
            risk_score += 1

        if grade < 75:
            risk_score += 2
        elif grade < 85:
            risk_score += 1

        if behavior >= 5:
            risk_score += 2
        elif behavior >= 2:
            risk_score += 1

        if risk_score >= 5:
            return "High Risk"
        elif risk_score >= 3:
            return "Medium Risk"
        else:
            return "Low Risk"
