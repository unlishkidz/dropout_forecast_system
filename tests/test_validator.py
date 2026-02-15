import pytest
from src.validator import Validator

def test_invalid_attendance():
    with pytest.raises(ValueError):
        Validator.validate_attendance(150)

def test_invalid_grade():
    with pytest.raises(ValueError):
        Validator.validate_grade(-10)

def test_invalid_behavior():
    with pytest.raises(ValueError):
        Validator.validate_behavior(-1)
