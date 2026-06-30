from confidence import calculate_confidence
from normalizer import normalize_email
from normalizer import normalize_phone
from normalizer import normalize_skills
import uuid
import re
def merge_data(csv_data, resume_data):
    candidate = {}

    candidate["candidate_id"] = str(uuid.uuid4())

    # Name
    candidate["full_name"] = resume_data.get("name") or csv_data.get("name")

    # Email
    resume_email = normalize_email(resume_data.get("email"))
    csv_email = normalize_email(csv_data.get("email"))

    candidate["emails"] = []

    if resume_email or csv_email:

        email_value = resume_email if resume_email else csv_email

        candidate["emails"].append({
            "value": email_value,
            "confidence": calculate_confidence(
                resume_email is not None,
                csv_email is not None
            ),
            "sources": [
                source
                for source, exists in [
                    ("resume", resume_email),
                    ("csv", csv_email)
                ]
                if exists
            ]
        })

    # Phone
    resume_phone = normalize_phone(resume_data.get("phone"))
    csv_phone = normalize_phone(csv_data.get("phone"))

    candidate["phones"] = []

    if resume_phone or csv_phone:

        phone_value = resume_phone if resume_phone else csv_phone

        candidate["phones"].append({
            "value": phone_value,
            "confidence": calculate_confidence(
                resume_phone is not None,
                csv_phone is not None
            ),
            "sources": [
                source
                for source, exists in [
                    ("resume", resume_phone),
                    ("csv", csv_phone)
                ]
                if exists
            ]
        })

    # Job Title
    candidate["headline"] = csv_data.get("title")

    # Experience
    experience = resume_data.get("experience")

    years = None

    if experience:
        match = re.search(r"\d+", experience)
        if match:
            years = int(match.group())

    candidate["years_experience"] = years
    candidate["experience"] = [
        {
            "company": csv_data.get("current_company"),
            "title": csv_data.get("title"),
            "start": None,
            "end": None,
            "summary": None
        }
    ]

    # Skills
    candidate["skills"] = []

    for skill in normalize_skills(resume_data.get("skills", [])):
        candidate["skills"].append({
            "name": skill,
            "confidence": 0.8,
            "sources": ["resume"]
        })
    candidate["location"] = {
        "city": None,
        "region": None,
        "country": None
    }

    candidate["links"] = {
        "linkedin": None,
        "github": None,
        "portfolio": None
    }

    # Education
    candidate["education"] = [
        {
            "institution": None,
            "degree": resume_data.get("education"),
            "field": None,
            "end_year": None
        }
    ]
    candidate["provenance"] = [
        {
            "field": "full_name",
            "source": "resume"
        },
        {
            "field": "emails",
            "source": "resume,csv"
        },
        {
            "field": "phones",
            "source": "resume,csv"
        },
        {
            "field": "skills",
            "source": "resume"
        }
    ]
    candidate["overall_confidence"] = 0.92
    return candidate