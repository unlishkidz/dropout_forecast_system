class Validator:
    @staticmethod
    def validate_attendance(rate):
        if rate < 0 or rate > 100:
            raise ValueError("Attendance must be between 0 and 100")

    @staticmethod
    def validate_grade(grade):
        if grade < 0 or grade > 100:
            raise ValueError("Grade must be between 0 and 100")

    @staticmethod
    def validate_behavior(incidents):
        if incidents < 0:
            raise ValueError("Behavior incidents cannot be negative")
