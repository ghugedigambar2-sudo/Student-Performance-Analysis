import streamlit as st
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="Student Performance Dashboard",
    page_icon="📊",
    layout="wide"
)

# Main heading
st.title("📊 Student Performance Analysis")

st.write("Welcome to my Student Performance Dashboard!")

# Load dataset
df = pd.read_csv("data/students.csv")

# Display dataset
st.subheader("Student Dataset")
st.dataframe(df)

df = pd.read_csv("data/students.csv")
# Calculate student statistics

total_students = len(df)

df["Total"] = df[
    ["Math", "Python", "English", "Science"]
].sum(axis=1)

df["Average"] = df[
    ["Math", "Python", "English", "Science"]
].mean(axis=1)

class_average = df["Average"].mean()
highest_marks = df["Total"].max()
lowest_marks = df["Total"].min()

# Display KPI cards

st.subheader("Class Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Students", total_students)
col2.metric("Class Average", f"{class_average:.2f}")
col3.metric("Highest Total", highest_marks)
col4.metric("Lowest Total", lowest_marks)
# Student Performance Chart

st.subheader("Student Performance Comparison")

st.bar_chart(
    df,
    x="Name",
    y="Total",
    x_label="Student Name",
    y_label="Total Marks"
)
# Subject-wise Average Performance

st.subheader("Subject-wise Average Performance")

subject_averages = df[
    ["Math", "Python", "English", "Science"]
].mean()

st.bar_chart(subject_averages)
# Student Filter

st.subheader("Individual Student Analysis")

selected_student = st.selectbox(
    "Select a Student",
    df["Name"]
)

student_data = df[df["Name"] == selected_student]

st.write("Performance Details")

st.dataframe(student_data)
# Grade Distribution

st.subheader("Grade Distribution")

def calculate_grade(avg):
    if avg >= 90:
        return "A+"
    elif avg >= 80:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 40:
        return "D"
    else:
        return "F"

df["Grade"] = df["Average"].apply(calculate_grade)

grade_counts = df["Grade"].value_counts()

st.bar_chart(grade_counts)
# Pass and Fail Analysis

st.subheader("Pass vs Fail Analysis")

pass_condition = (
    (df["Math"] >= 40) &
    (df["Python"] >= 40) &
    (df["English"] >= 40) &
    (df["Science"] >= 40)
)

pass_count = pass_condition.sum()
fail_count = (~pass_condition).sum()

pass_percentage = (pass_count / len(df)) * 100

col1, col2, col3 = st.columns(3)

col1.metric("Passed Students", pass_count)
col2.metric("Failed Students", fail_count)
col3.metric("Pass Percentage", f"{pass_percentage:.1f}%")

pass_fail_data = pd.Series({
    "Passed": pass_count,
    "Failed": fail_count
})

st.bar_chart(pass_fail_data)