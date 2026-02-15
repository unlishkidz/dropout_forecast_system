from src.student import Student

def test_student_creation():
    s = Student("John", 80, 85, 1)
    assert s.name == "John"
