def merge_data(csv_data, json_data, resume_data):
    merged = {}
    provenance = {}
    # Priority: JSON > CSV > Resume
    merged["candidate_id"] = csv_data.get("candidate_id")
    provenance["candidate_id"] = "csv"
    
    if json_data.get("name"):
        merged["name"] = json_data["name"]
        provenance["name"] = "JSON"
    elif csv_data.get("name"):
        merged["name"] = csv_data["name"]
        provenance["name"] = "CSV"
    else:
        merged["name"] = resume_data.get("name")
        provenance["name"] = "Resume"
        
    if json_data.get("email"):
        merged["email"] = json_data["email"]
        provenance["email"] = "JSON"
    elif csv_data.get("email"):
        merged["email"] = csv_data["email"]
        provenance["email"] = "CSV"
    else:
        merged["email"] = resume_data.get("email")
        provenance["email"] = "Resume"
 
    if json_data.get("phone"):
        merged["phone"] = json_data["phone"]
        provenance["phone"] = "JSON"
    elif csv_data.get("phone"):
        merged["phone"] = csv_data["phone"]
        provenance["phone"] = "CSV"
    else:
        merged["phone"] = resume_data.get("phone")
        provenance["phone"] = "Resume"
        
    if json_data.get("experience"):
        merged["experience"] = json_data["experience"]
        provenance["experience"] = "JSON"
    elif csv_data.get("experience"):
        merged["experience"] = csv_data["experience"]
        provenance["experience"] = "CSV"
    else:
        merged["experience"] = resume_data.get("experience")
        provenance["experience"] = "Resume"
        
    merged["education"] = (
        json_data.get("education")
        or csv_data.get("education")
        or resume_data.get("education")
    )
    # Merge skills from all sources
    skills = []
    skill_sources = []
    for source in [json_data, csv_data, resume_data]:
        if "skills" not in source or not source["skills"]:
            continue
        source_skills = source["skills"]
        # Convert a single string into a list
        if isinstance(source_skills, str):
            source_skills = [source_skills]
            
        if source == json_data:
            skill_sources.append("JSON")
        elif source == csv_data:
            skill_sources.append("CSV")
        elif source == resume_data:
            skill_sources.append("Resume")
            
        for skill in source["skills"]:
            if skill not in skills:
                skills.append(skill)

    merged["skills"] = skills
    provenance["skills"] = skill_sources
    # Confidence Score
    confidence = []
    if json_data:
        confidence.append(0.95)
    if csv_data:
        confidence.append(0.90)
    if resume_data:
        confidence.append(0.80)
    merged["confidence_score"] = round(sum(confidence) / len(confidence), 2)
    merged["provenance"] = provenance
    return merged