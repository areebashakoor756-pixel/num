import streamlit as st

# Title
st.title("Adjectives vs Adverbs Tool for Students")

# Instructions
st.write("""
Enter student names and marks for an adjective vs adverb test. 
The tool will record scores and provide feedback.
""")

# Input student data
student_name = st.text_input("Enter Student Name")
marks = st.number_input("Enter Marks (out of 100)", min_value=0, max_value=100, step=1)

if st.button("Add Student"):
    if "students" not in st.session_state:
        st.session_state.students = []
    st.session_state.students.append({"name": student_name, "marks": marks})
    st.success(f"Added {student_name} with {marks} marks!")

# Display students and marks
if "students" in st.session_state and st.session_state.students:
    st.subheader("Student Scores")
    for student in st.session_state.students:
        st.write(f"**{student['name']}**: {student['marks']} marks")
