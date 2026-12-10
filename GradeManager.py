import streamlit as st


def get_grade(mark: int | float) -> str:
    """Return letter grade based on standard 0-100 scale."""
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "F"


st.title("Student Grade Manager")

# Initialize session state so the student list persists across Streamlit reruns
if "students" not in st.session_state:
    st.session_state.students = []

# Form to add a student
with st.form("add_student_form", clear_on_submit=True):
    name = st.text_input("Name")
    mark = st.number_input("Mark", min_value=0, max_value=100, step=1)
    submitted = st.form_submit_button("Add")

    if submitted:
        if name.strip():
            st.session_state.students.append({
                "Name": name.strip(),
                "Mark": int(mark),
                "Grade": get_grade(mark),
            })
        else:
            st.warning("Please enter a student name.")

# Display student table and class metrics if records exist
if st.session_state.students:
    st.table(st.session_state.students)

    marks = [student["Mark"] for student in st.session_state.students]
    avg_mark = sum(marks) / len(marks)
    highest_mark = max(marks)
    lowest_mark = min(marks)

    col1, col2, col3 = st.columns(3)
    col1.metric("Average", f"{avg_mark:.1f}")
    col2.metric("Highest", highest_mark)
    col3.metric("Lowest", lowest_mark)