from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


ROLE_SKILLS = {
    "AI Engineer": [
        "python", "machine learning", "deep learning",
        "sql", "numpy", "pandas", "scikit-learn",
        "tensorflow", "pytorch", "nlp"
    ],
    "Machine Learning Engineer": [
        "python", "machine learning", "statistics",
        "numpy", "pandas", "scikit-learn",
        "tensorflow", "pytorch", "data preprocessing"
    ],
    "Data Scientist": [
        "python", "sql", "statistics", "pandas",
        "numpy", "machine learning", "data visualization",
        "matplotlib", "scikit-learn"
    ],
    "Python Developer": [
        "python", "sql", "flask", "django",
        "api", "git", "oop", "data structures"
    ]
}


def analyze_resume(resume_text, selected_role):

    resume_text = resume_text.lower()
    required_skills = ROLE_SKILLS[selected_role]

    matched_skills = []
    missing_skills = []

    for skill in required_skills:
        if skill.lower() in resume_text:
            matched_skills.append(skill)
        else:
            missing_skills.append(skill)

    skill_score = (
        len(matched_skills) / len(required_skills)
    ) * 100

    role_description = " ".join(required_skills)

    vectorizer = TfidfVectorizer()

    try:
        vectors = vectorizer.fit_transform([
            resume_text,
            role_description
        ])

        similarity = cosine_similarity(
            vectors[0:1],
            vectors[1:2]
        )[0][0] * 100

    except ValueError:
        similarity = 0

    final_score = round(
        (skill_score * 0.7) + (similarity * 0.3), 2
    )

    sections = {
        "Education": ["education", "degree", "b.tech", "bachelor"],
        "Projects": ["project", "developed", "built"],
        "Experience": ["experience", "internship", "worked"],
        "Certifications": ["certification", "certificate"],
        "Professional Summary": ["summary", "objective"]
    }

    section_status = {}

    for section, keywords in sections.items():
        section_status[section] = any(
            word in resume_text for word in keywords
        )

    suggestions = []

    if missing_skills:
        suggestions.append(
            "Learn these missing skills: " +
            ", ".join(missing_skills)
        )

    if not section_status["Projects"]:
        suggestions.append(
            "Add practical projects to your resume."
        )

    if not section_status["Certifications"]:
        suggestions.append(
            "Add relevant certifications if you have completed any."
        )

    if not section_status["Professional Summary"]:
        suggestions.append(
            "Add a short professional summary."
        )

    if not suggestions:
        suggestions.append(
            "Good work! Keep improving your projects and practical skills."
        )

    return {
        "score": final_score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "section_status": section_status,
        "suggestions": suggestions
    }