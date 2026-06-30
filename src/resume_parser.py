import re

def parse_resume(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read()

    data = {}

    # Split into lines and remove empty lines
    lines = [line.strip() for line in text.split("\n") if line.strip()]

    # Name (first line)
    data["name"] = lines[0]

    # Email
    email = re.search(r'[\w\.-]+@[\w\.-]+', text)
    data["email"] = email.group() if email else None

    # Phone
    phone = re.search(r'\+?\d[\d\s-]{9,}', text)
    data["phone"] = phone.group().strip() if phone else None

    # Experience
    exp = re.search(r'Experience:\s*(.*)', text)
    data["experience"] = exp.group(1).strip() if exp else None

    # Education
    edu = re.search(r'Education:\s*(.*)', text)
    data["education"] = edu.group(1).strip() if edu else None

    # Skills
    skills = []

    if "Skills:" in text:
        skill_text = text.split("Skills:")[1]

        if "Education:" in skill_text:
            skill_text = skill_text.split("Education:")[0]

        skills = [line.strip() for line in skill_text.split("\n") if line.strip()]

    data["skills"] = skills

    return data