import pandas as pd
import json
import pdfplumber
import re
import phonenumbers

def read_csv(file_path):
    df = pd.read_csv(file_path)
    data = df.iloc[0].to_dict()
    if "skills" in data and pd.notna(data["skills"]):
        data["skills"] = [skill.strip() for skill in str(data["skills"]).split(",")]
    else:
        data["skills"] = []
    return data

def read_json(file_path):
    with open(file_path, "r") as file:
        return json.load(file)

def read_resume(file_path):
    text = ""
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return extract_resume_details(text)

def extract_resume_details(text):
    data = {}
    # Name (Assume first line)
    lines = text.split("\n")
    name = None
    for line in lines:
        line = line.strip()
        if line:                 # First non-empty line
            name = line
            break
    data["name"] = name
    # Email
    email = re.search(r'[\w\.-]+@[\w\.-]+\.\w+', text)
    data["email"] = email.group() if email else None
    # Phone
    phone = re.search(r'(\+91[\s-]?)?[6-9]\d{9}', text)
    data["phone"] = phone.group() if phone else None
    # Skills
    skills_list = [
        "Python", "Java", "SQL", "HTML", "CSS", "Machine Learning", "OpenCV",
        "Pandas", "NumPy", "JavaScript", "C", "C++", "AI", "Data Science", "TensorFlow"
    ]
    found_skills = []
    for skill in skills_list:
        if skill.lower() in text.lower():
            found_skills.append(skill)
    data["skills"] = found_skills
    return data

def normalize_email(email):
    if not email:
        return None
    return email.strip().lower()

def normalize_phone(phone):
    if not phone:
        return None
    phone = str(phone)
    try:
        number = phonenumbers.parse(phone, "IN")
        if phonenumbers.is_valid_number(number):
            return phonenumbers.format_number(
                number,
                phonenumbers.PhoneNumberFormat.E164
            )
    except:
        return None
    return None

def normalize_skills(skills):
    if not skills:
        return []
    normalized = []
    for skill in skills:
        skill = skill.strip().title()
        if skill not in normalized:
            normalized.append(skill)
    return normalized

def normalize_data(data):
    data["email"] = normalize_email(data.get("email"))
    data["phone"] = normalize_phone(data.get("phone"))
    data["skills"] = normalize_skills(data.get("skills", []))
    return data