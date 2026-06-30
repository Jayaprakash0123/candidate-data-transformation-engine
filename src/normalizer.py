import re

# Normalize Email
def normalize_email(email):
    if email:
        return email.strip().lower()
    return None


# Normalize Phone
def normalize_phone(phone):
    if not phone:
        return None

    # Remove spaces, -, ()
    phone = re.sub(r"[^\d]", "", phone)

    # If it has only 10 digits, assume India (+91)
    if len(phone) == 10:
        phone = "91" + phone

    return "+" + phone


# Normalize Skills
def normalize_skills(skills):

    unique = []

    for skill in skills:

        skill = skill.strip().title()

        if skill not in unique:
            unique.append(skill)

    return unique