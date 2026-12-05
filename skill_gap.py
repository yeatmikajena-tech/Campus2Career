ROLE_SKILLS = {
    "AI Engineer": [
        "Python", "Machine Learning", "Deep Learning",
        "SQL", "NumPy", "Pandas", "Scikit-learn",
        "TensorFlow", "PyTorch", "NLP"
    ],

    "Machine Learning Engineer": [
        "Python", "Machine Learning", "Statistics",
        "NumPy", "Pandas", "Scikit-learn",
        "TensorFlow", "PyTorch", "Data Preprocessing"
    ],

    "Data Scientist": [
        "Python", "SQL", "Statistics", "Pandas",
        "NumPy", "Machine Learning",
        "Matplotlib", "Data Visualization"
    ],

    "Python Developer": [
        "Python", "SQL", "Flask", "Django",
        "API", "Git", "OOP", "Data Structures"
    ]
}


def calculate_skill_gap(selected_role, user_skills):

    required_skills = ROLE_SKILLS[selected_role]

    user_skills = [
        skill.strip().lower()
        for skill in user_skills.split(",")
        if skill.strip()
    ]

    matched = []
    missing = []

    for skill in required_skills:
        if skill.lower() in user_skills:
            matched.append(skill)
        else:
            missing.append(skill)

    percentage = round(
        (len(matched) / len(required_skills)) * 100, 2
    )

    return {
        "required": required_skills,
        "matched": matched,
        "missing": missing,
        "percentage": percentage
    }