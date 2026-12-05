import streamlit as st
import pdfplumber

from database import (
    init_db,
    save_student,
    get_students,
    get_student_count
)

from resume_analyzer import (
    analyze_resume,
    ROLE_SKILLS
)

from skill_gap import calculate_skill_gap
from interview import get_questions
from analytics import show_analytics


# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="Campus2Career",
    page_icon="🎓",
    layout="wide"
)

init_db()


# ---------------- SIDEBAR NAVIGATION ----------------

st.sidebar.title("🎓 Campus2Career")

st.sidebar.write(
    "AI-Powered Placement Intelligence Platform"
)

page = st.sidebar.selectbox(
    "Navigate",
    [
        "Dashboard",
        "Student Profile",
        "Resume Analyzer",
        "Skill Gap Analysis",
        "Interview Preparation",
        "Saved Students",
        "Placement Analytics"
    ]
)


# ---------------- DASHBOARD ----------------

if page == "Dashboard":

    st.title("🎓 Campus2Career")

    st.subheader(
        "AI-Powered Placement Intelligence Platform"
    )

    st.write(
        "A platform to help students analyze resumes, "
        "identify skill gaps and prepare for interviews."
    )

    total_students = get_student_count()

    col1, col2, col3 = st.columns(3)

    col1.metric("Registered Students", total_students)
    col2.metric("Career Roles", len(ROLE_SKILLS))
    col3.metric("Platform Status", "Active")

    st.divider()

    st.subheader("Platform Features")

    col1, col2 = st.columns(2)

    with col1:
        st.info("📄 Resume Analyzer\n\nAnalyze resume skills and role relevance.")

        st.info("🎯 Skill Gap Analysis\n\nFind missing skills for your target career.")

        st.info("👨‍🎓 Student Profile\n\nSave student information in the database.")

    with col2:
        st.info("💼 Interview Preparation\n\nPractice role-based interview questions.")

        st.info("📊 Placement Analytics\n\nView student and CGPA analytics.")

        st.info("💾 Saved Students\n\nAccess registered student records.")


# ---------------- STUDENT PROFILE ----------------

elif page == "Student Profile":

    st.title("👨‍🎓 Student Profile")

    st.write("Enter your academic and technical details.")

    with st.form("student_profile_form"):

        name = st.text_input("Full Name")
        email = st.text_input("Email Address")

        branch = st.selectbox(
            "Branch",
            [
                "Computer Science",
                "Information Technology",
                "Electrical Engineering",
                "Mechanical Engineering",
                "Civil Engineering",
                "Electronics Engineering",
                "Other"
            ]
        )

        cgpa = st.number_input(
            "CGPA",
            min_value=0.0,
            max_value=10.0,
            step=0.01
        )

        skills = st.text_area(
            "Technical Skills",
            placeholder="Python, SQL, Machine Learning, DSA"
        )

        submitted = st.form_submit_button("Save Profile")

        if submitted:

            if not name.strip():
                st.error("Please enter your name.")

            elif not email.strip():
                st.error("Please enter your email.")

            else:
                save_student(
                    name.strip(),
                    email.strip(),
                    branch,
                    cgpa,
                    skills.strip()
                )

                st.success("Student profile saved successfully!")


# ---------------- RESUME ANALYZER ----------------

elif page == "Resume Analyzer":

    st.title("📄 AI Resume Analyzer")

    st.write(
        "Upload your PDF resume and analyze its relevance "
        "to your selected career role."
    )

    selected_role = st.selectbox(
        "Select Target Role",
        list(ROLE_SKILLS.keys())
    )

    uploaded_file = st.file_uploader(
        "Upload Resume (PDF)",
        type=["pdf"]
    )

    if uploaded_file is not None:

        if st.button("Analyze Resume"):

            try:
                with pdfplumber.open(uploaded_file) as pdf:

                    resume_text = ""

                    for page_data in pdf.pages:
                        resume_text += (
                            page_data.extract_text() or ""
                        ) + "\n"

                if not resume_text.strip():
                    st.error(
                        "No readable text found. "
                        "Please upload a text-based PDF."
                    )

                else:
                    result = analyze_resume(
                        resume_text,
                        selected_role
                    )

                    st.session_state["resume_result"] = result

                    st.session_state["resume_text"] = resume_text

            except Exception as error:
                st.error(f"Could not read PDF: {error}")

    if "resume_result" in st.session_state:

        result = st.session_state["resume_result"]

        st.divider()

        st.subheader("Resume Analysis Result")

        st.metric(
            "Resume Match Score",
            f"{result['score']}%"
        )

        st.progress(
            min(result["score"] / 100, 1.0)
        )

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Matched Skills")

            if result["matched_skills"]:
                for skill in result["matched_skills"]:
                    st.success(skill)
            else:
                st.info("No matching skills detected.")

        with col2:
            st.subheader("Missing Skills")

            if result["missing_skills"]:
                for skill in result["missing_skills"]:
                    st.warning(skill)
            else:
                st.success("All listed skills matched.")

        st.divider()

        st.subheader("Resume Section Check")

        for section, found in result["section_status"].items():

            if found:
                st.success(f"{section}: Found")
            else:
                st.warning(f"{section}: Not detected")

        st.subheader("Improvement Suggestions")

        for suggestion in result["suggestions"]:
            st.write("•", suggestion)

        st.caption(
            "Note: This is an automated keyword and text-similarity "
            "analysis. It is not a professional hiring decision."
        )


# ---------------- SKILL GAP ANALYSIS ----------------

elif page == "Skill Gap Analysis":

    st.title("🎯 Skill Gap Analysis")

    st.write(
        "Compare your current skills with the skills "
        "required for your target career."
    )

    selected_role = st.selectbox(
        "Choose Career Role",
        list(ROLE_SKILLS.keys())
    )

    user_skills = st.text_area(
        "Enter Your Current Skills",
        placeholder="Python, SQL, NumPy, Pandas"
    )

    if st.button("Analyze Skill Gap"):

        if not user_skills.strip():
            st.error("Please enter your current skills.")

        else:
            result = calculate_skill_gap(
                selected_role,
                user_skills
            )

            st.subheader("Your Skill Match")

            st.metric(
                "Skill Match Percentage",
                f"{result['percentage']}%"
            )

            st.progress(result["percentage"] / 100)

            col1, col2 = st.columns(2)

            with col1:
                st.subheader("Skills You Have")

                if result["matched"]:
                    for skill in result["matched"]:
                        st.success(skill)
                else:
                    st.info("No matching skills found.")

            with col2:
                st.subheader("Skills You Need")

                if result["missing"]:
                    for skill in result["missing"]:
                        st.warning(skill)
                else:
                    st.success("You have all listed skills!")

            st.subheader("Complete Required Skills")

            st.write(", ".join(result["required"]))


# ---------------- INTERVIEW PREPARATION ----------------

elif page == "Interview Preparation":

    st.title("💼 Interview Preparation")

    st.write(
        "Practice technical questions based on your "
        "selected career role."
    )

    selected_role = st.selectbox(
        "Select Interview Role",
        list(ROLE_SKILLS.keys())
    )

    questions = get_questions(selected_role)

    st.subheader(f"{selected_role} Interview Questions")

    for number, question in enumerate(questions, start=1):

        with st.expander(f"Question {number}"):

            st.write(question)

            st.text_area(
                "Write Your Answer",
                key=f"{selected_role}_{number}"
            )


# ---------------- SAVED STUDENTS ----------------

elif page == "Saved Students":

    st.title("💾 Saved Students")

    students = get_students()

    if students:

        st.success(f"{len(students)} student records found.")

        for student in students:

            with st.expander(
                f"{student[1]} — {student[3]}"
            ):

                st.write("**Student ID:**", student[0])
                st.write("**Name:**", student[1])
                st.write("**Email:**", student[2])
                st.write("**Branch:**", student[3])
                st.write("**CGPA:**", student[4])
                st.write("**Skills:**", student[5])
                st.write("**Created At:**", student[6])

    else:
        st.info("No student records found. Add a profile first.")


# ---------------- PLACEMENT ANALYTICS ----------------

elif page == "Placement Analytics":

    st.title("📊 Placement Analytics")

    students = get_students()

    show_analytics(students)


# ---------------- FOOTER ----------------

st.sidebar.divider()

st.sidebar.caption("Campus2Career | Student Placement Platform")