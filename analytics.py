import streamlit as st
import pandas as pd


def show_analytics(students):

    st.subheader("Placement Analytics")

    if not students:
        st.info("No student records available yet.")
        return

    columns = [
        "ID", "Name", "Email", "Branch",
        "CGPA", "Skills", "Created At"
    ]

    df = pd.DataFrame(students, columns=columns)

    total_students = len(df)
    average_cgpa = pd.to_numeric(
        df["CGPA"], errors="coerce"
    ).mean()

    col1, col2 = st.columns(2)

    col1.metric("Total Students", total_students)

    if pd.notna(average_cgpa):
        col2.metric("Average CGPA", round(average_cgpa, 2))
    else:
        col2.metric("Average CGPA", "N/A")

    st.divider()

    st.subheader("Students by Branch")

    branch_counts = df["Branch"].value_counts()
    st.bar_chart(branch_counts)

    st.subheader("CGPA Distribution")

    cgpa_values = pd.to_numeric(
        df["CGPA"], errors="coerce"
    ).dropna()

    if not cgpa_values.empty:
        st.bar_chart(cgpa_values)
    else:
        st.info("CGPA data is not available.")

    st.subheader("Student Records")
    st.dataframe(df, use_container_width=True)