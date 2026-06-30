import sys
import os

sys.path.append(os.path.abspath("src"))

from normalizer import normalize_email, normalize_phone, normalize_skills
from normalizer import normalize_email, normalize_phone, normalize_skills

def test_email():
    assert normalize_email("John@GMAIL.com") == "john@gmail.com"

def test_phone():
    assert normalize_phone("9876543210") == "+919876543210"

def test_skills():
    skills = ["python", "Python", "JAVA"]

    assert normalize_skills(skills) == [
        "Python",
        "Java"
    ]