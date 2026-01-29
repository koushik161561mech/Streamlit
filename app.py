import streamlit as st

st.title("🎓 Student Management System")

# Initialize student list
if "students" not in st.session_state:
    st.session_state.students = []

# Sidebar Menu
menu = st.sidebar.selectbox(
    "Menu",
    ["Add Student", "View Students", "Search Student", "Delete Student"]
)

# ---------------- ADD STUDENT ----------------
if menu == "Add Student":
    st.header("Add Student Details")

    roll = st.text_input("Roll Number")
    name = st.text_input("Student Name")
    dept = st.text_input("Department")
    year = st.selectbox("Year", ["I", "II", "III","IV"])

    if st.button("Add Student"):
        if roll and name and dept:
            st.session_state.students.append({
                "Roll No": roll,
                "Name": name,
                "Department": dept,
                "Year": year
            })
            st.success("Student Added Successfully")
        else:
            st.warning("Please fill all details")

# ---------------- VIEW STUDENTS ----------------
elif menu == "View Students":
    st.header("Student List")

    if st.session_state.students:
        st.table(st.session_state.students)
    else:
        st.info("No students available")

# ---------------- SEARCH STUDENT ----------------
elif menu == "Search Student":
    st.header("Search Student")

    search_roll = st.text_input("Enter Roll Number")

    if st.button("Search"):
        for student in st.session_state.students:
            if student["Roll No"] == search_roll:
                st.success("Student Found")
                st.write(student)
                break
        else:
            st.error("Student Not Found")

# ---------------- DELETE STUDENT ----------------
elif menu == "Delete Student":
    st.header("Delete Student")

    delete_roll = st.text_input("Enter Roll Number to Delete")

    if st.button("Delete"):
        for student in st.session_state.students:
            if student["Roll No"] == delete_roll:
                st.session_state.students.remove(student)
                st.success("Student Deleted Successfully")
                break
        else:
            st.error("Student Not Found")
