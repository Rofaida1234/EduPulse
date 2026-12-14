import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# Page Configuration
st.set_page_config(
    page_title="EduPulse | Student Analytics",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)
# =====================================
# STEP 9: ADVANCED DASHBOARD DESIGN
# =====================================

st.markdown("""
<style>

/* Main Background */
.stApp {
    background-color: #F5F7FB;
}

/* Main Titles */
h1, h2, h3 {
    color: #172554;
    font-family: Arial, sans-serif;
    font-weight: 700;
}

/* Metric Cards */
[data-testid="stMetric"] {
    background-color: white;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #E2E8F0;
    box-shadow: 0 2px 8px rgba(0,0,0,0.04);
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #172554;
}

/* Sidebar Text */
[data-testid="stSidebar"] * {
    color: white !important;
}

/* Buttons */
.stButton > button {
    border-radius: 8px;
    background-color: #2563EB;
    color: white;
    border: none;
}

/* Dataframe */
[data-testid="stDataFrame"] {
    border-radius: 10px;
}
/* Sidebar Styling */
[data-testid="stSidebar"] {
    border-right: 1px solid #263B65;
}

/* Sidebar Headings */
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #FFFFFF;
}

/* Section Spacing */
[data-testid="stVerticalBlock"] {
    gap: 1rem;
}

/* Metric Labels */
[data-testid="stMetricLabel"] {
    color: #64748B;
    font-weight: 600;
}

/* Metric Values */
[data-testid="stMetricValue"] {
    color: #172554;
    font-weight: 700;
}

/* Charts */
[data-testid="stPlotlyChart"] {
    background-color: #FFFFFF;
    padding: 12px;
    border-radius: 12px;
    border: 1px solid #E2E8F0;
}

/* Data Table */
[data-testid="stDataFrame"] {
    border: 1px solid #E2E8F0;
    border-radius: 12px;
}

/* Footer */
footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)

# Main Title
st.title("🎓 EduPulse")
st.subheader("Student Performance Analytics Dashboard")

st.write(
    "Transforming educational data into meaningful insights."
)

st.info(
    "Welcome to EduPulse! Your student analytics platform."
)
# =====================================
# STEP 2: STUDENT DATA GENERATION
# =====================================

from pathlib import Path

DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True)

DATA_FILE = DATA_DIR / "students.csv"


@st.cache_data
def generate_data():

    if DATA_FILE.exists():
        return pd.read_csv(DATA_FILE)

    np.random.seed(42)

    subjects = [
        "Mathematics",
        "Computer Science",
        "Physics",
        "English",
        "Statistics"
    ]

    grades = ["Grade 10", "Grade 11", "Grade 12"]

    records = []

    for i in range(1, 121):

        student_name = f"Student {i:03d}"
        grade = np.random.choice(grades)

        for subject in subjects:

            score = np.random.randint(40, 101)
            attendance = np.random.randint(55, 101)

            records.append({
                "student_id": f"STU{i:03d}",
                "student_name": student_name,
                "grade": grade,
                "subject": subject,
                "score": score,
                "attendance": attendance
            })

    df = pd.DataFrame(records)

    df.to_csv(DATA_FILE, index=False)

    return df


df = generate_data()
# =====================================
# STEP 5: INTERACTIVE FILTERS
# =====================================

st.sidebar.title("🎓 EduPulse")
st.sidebar.subheader("Dashboard Filters")

selected_grade = st.sidebar.selectbox(
    "Select Grade",
    ["All Grades"] + sorted(df["grade"].unique().tolist())
)

selected_subject = st.sidebar.selectbox(
    "Select Subject",
    ["All Subjects"] + sorted(df["subject"].unique().tolist())
)

# Apply filters
filtered_df = df.copy()

if selected_grade != "All Grades":
    filtered_df = filtered_df[
        filtered_df["grade"] == selected_grade
    ]

if selected_subject != "All Subjects":
    filtered_df = filtered_df[
        filtered_df["subject"] == selected_subject
    ]

st.success("Student dataset loaded successfully!")

st.write("Total records:", len(filtered_df))
st.write("Total students:", filtered_df["student_id"].nunique())
# Display student data
st.subheader("👩‍🎓 Student Dataset")

st.write("Preview of student records:")

st.dataframe(
    filtered_df.head(10),
    use_container_width=True,
    hide_index=True
)
st.success("Student table test")
st.write("Number of rows:", len(filtered_df.head(10)))




# =====================================
# STEP 3: KEY PERFORMANCE INDICATORS
# =====================================

# Calculate each student's average
student_summary = (
   filtered_df.groupby("student_id")
    .agg(
        average_score=("score", "mean"),
        attendance=("attendance", "mean")
    )
    .reset_index()
)

# Calculate KPIs
total_students = filtered_df["student_id"].nunique()

average_score = student_summary["average_score"].mean()

pass_rate = (
    student_summary["average_score"].ge(50).mean() * 100
)
attendance_rate = student_summary["attendance"].mean()
# Display dashboard metrics
st.divider()

st.header("📊 Performance Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Students",
    f"{total_students}"
)

col2.metric(
    "Average Score",
    f"{average_score:.1f}%"
)

col3.metric(
    "Pass Rate",
    f"{pass_rate:.1f}%"
)

col4.metric(
    "Attendance Rate",
    f"{attendance_rate:.1f}%"
)
# =====================================
# STEP 4: PERFORMANCE CHARTS
# =====================================

st.divider()
st.header("📈 Performance Insights")

# Average score by subject
subject_summary = (
    filtered_df.groupby("subject")["score"]
    .mean()
    .reset_index()
)

fig_subject = px.bar(
    subject_summary,
    x="subject",
    y="score",
    title="Average Score by Subject",
    color="score",
    text_auto=".1f",
    labels={
        "subject": "Subject",
        "score": "Average Score"
    }
)

st.plotly_chart(fig_subject, use_container_width=True)

# Average attendance by grade
grade_summary = (
    filtered_df.groupby("grade")["attendance"]
    .mean()
    .reset_index()
)

fig_attendance = px.bar(
    grade_summary,
    x="grade",
    y="attendance",
    title="Average Attendance by Grade",
    color="attendance",
    text_auto=".1f",
    labels={
        "grade": "Grade",
        "attendance": "Attendance Rate"
    }
)

st.plotly_chart(fig_attendance, use_container_width=True)
# =====================================
# STEP 7: STUDENT PERFORMANCE INSIGHTS
# =====================================

st.divider()
st.header("🎯 Student Performance Insights")

# Calculate individual student performance
insights_summary = (
    filtered_df.groupby("student_id")
    .agg(
        student_name=("student_name", "first"),
        grade=("grade", "first"),
        average_score=("score", "mean"),
        attendance=("attendance", "mean")
    )
    .reset_index()
)

# Find best and lowest performing students
best_student = insights_summary.loc[
    insights_summary["average_score"].idxmax()
]

lowest_student = insights_summary.loc[
    insights_summary["average_score"].idxmin()
]

# Find best subject
best_subject = (
    filtered_df.groupby("subject")["score"]
    .mean()
    .idxmax()
)

# Display student insights
col1, col2, col3 = st.columns(3)

col1.metric(
    "🏆 Top Student",
    best_student["student_name"],
    f'{best_student["average_score"]:.1f}% Average'
)

col2.metric(
    "⚠️ Lowest Performing",
    lowest_student["student_name"],
    f'{lowest_student["average_score"]:.1f}% Average'
)

col3.metric(
    "📚 Best Subject",
    best_subject
)

# Identify students who need attention
students_at_risk = insights_summary[
    (insights_summary["average_score"] < 60) |
    (insights_summary["attendance"] < 75)
]

st.subheader("⚠️ Students Who Need Attention")

st.write(
    "Students with an average score below 60% "
    "or attendance below 75%."
)

if not students_at_risk.empty:

    st.dataframe(
        students_at_risk.sort_values(
            "average_score"
        ),
        use_container_width=True,
        hide_index=True
    )

else:
    st.success("Great! No students currently need attention.")

# Automatic recommendations
st.subheader("💡 Automatic Recommendations")

if average_score < 60:
    st.warning(
        "Overall performance is low. "
        "Consider additional academic support."
    )
else:
    st.success(
        "Overall student performance is satisfactory."
    )

if attendance_rate < 75:
    st.warning(
        "Attendance needs improvement. "
        "Follow up with students who have low attendance."
    )
else:
    st.success(
        "Overall attendance rate is good."
    )

st.info(
    f"The strongest subject is {best_subject}. "
    "Consider using its teaching strategies "
    "to support other subjects."
)
# =====================================
# STEP 8: PERFORMANCE DISTRIBUTION
# =====================================

st.divider()
st.header("📊 Performance Distribution & Risk Analysis")

# Classify student performance
def classify_performance(row):

    if row["average_score"] < 60 or row["attendance"] < 75:
        return "At Risk"

    elif row["average_score"] < 75 or row["attendance"] < 85:
        return "Needs Improvement"

    else:
        return "Good Performance"


insights_summary["performance_level"] = (
    insights_summary.apply(classify_performance, axis=1)
)

# Performance Distribution
performance_counts = (
    insights_summary["performance_level"]
    .value_counts()
    .reset_index()
)

performance_counts.columns = [
    "Performance Level",
    "Number of Students"
]

col1, col2 = st.columns(2)

with col1:

    fig_distribution = px.pie(
        performance_counts,
        names="Performance Level",
        values="Number of Students",
        title="Student Performance Distribution",
        hole=0.4
    )

    st.plotly_chart(
        fig_distribution,
        use_container_width=True
    )

with col2:

    fig_risk = px.bar(
        performance_counts,
        x="Performance Level",
        y="Number of Students",
        title="Student Risk Analysis",
        text_auto=True,
        color="Performance Level"
    )

    st.plotly_chart(
        fig_risk,
        use_container_width=True
    )

# Performance Summary
st.subheader("📋 Performance Summary")

total_risk = (
    insights_summary["performance_level"]
    .eq("At Risk")
    .sum()
)

risk_percentage = (
    total_risk / len(insights_summary) * 100
)

st.metric(
    "Students At Risk",
    total_risk,
    f"{risk_percentage:.1f}% of students"
)

if risk_percentage >= 30:
    st.warning(
        "High Risk: Many students need immediate academic support."
    )

elif risk_percentage > 0:
    st.info(
        "Moderate Risk: Some students need additional attention."
    )

else:
    st.success(
        "Excellent! No students are currently classified as At Risk."
    )
# =====================================
# STEP 10: ADVANCED ANALYTICS
# =====================================

st.divider()
st.header("📊 Advanced Score Analytics")

# Score Distribution
fig_histogram = px.histogram(
    filtered_df,
    x="score",
    nbins=12,
    title="Student Score Distribution",
    labels={
        "score": "Student Score",
        "count": "Number of Records"
    },
    color_discrete_sequence=["#2563EB"]
)

fig_histogram.update_layout(
    xaxis_title="Score",
    yaxis_title="Number of Records",
    bargap=0.1
)

st.plotly_chart(
    fig_histogram,
    use_container_width=True
)

# Score Categories
score_categories = pd.cut(
    filtered_df["score"],
    bins=[0, 50, 60, 75, 90, 100],
    labels=[
        "Below 50",
        "50-60",
        "60-75",
        "75-90",
        "90-100"
    ],
    include_lowest=True
)

category_counts = (
    score_categories.value_counts()
    .sort_index()
    .reset_index()
)

category_counts.columns = [
    "Score Range",
    "Number of Records"
]

fig_categories = px.bar(
    category_counts,
    x="Score Range",
    y="Number of Records",
    title="Students by Score Range",
    text_auto=True,
    color="Number of Records"
)

st.plotly_chart(
    fig_categories,
    use_container_width=True
)
# =====================================
# STEP 10: ATTENDANCE & SCORE CORRELATION
# =====================================

st.divider()
st.header("📈 Attendance vs Academic Performance")

# Create Scatter Plot
fig_correlation = px.scatter(
    insights_summary,
    x="attendance",
    y="average_score",
    hover_name="student_name",
    color="grade",
    title="Relationship Between Attendance and Average Score",
    labels={
        "attendance": "Attendance Rate (%)",
        "average_score": "Average Score (%)",
        "grade": "Grade"
    }
)

fig_correlation.update_layout(
    xaxis_range=[0, 100],
    yaxis_range=[0, 100]
)

st.plotly_chart(
    fig_correlation,
    use_container_width=True
)

# Calculate Correlation
correlation = insights_summary[
    "attendance"
].corr(insights_summary["average_score"])

st.subheader("🔍 Correlation Analysis")

col1, col2 = st.columns(2)

col1.metric(
    "Attendance-Score Correlation",
    f"{correlation:.2f}"
)

if correlation > 0.5:
    interpretation = "Strong Positive Relationship"

elif correlation > 0.2:
    interpretation = "Moderate Positive Relationship"

elif correlation < -0.5:
    interpretation = "Strong Negative Relationship"

elif correlation < -0.2:
    interpretation = "Moderate Negative Relationship"

else:
    interpretation = "Weak or No Linear Relationship"

col2.metric(
    "Correlation Interpretation",
    interpretation
)

st.info(
    "Correlation measures the relationship between attendance "
    "and academic performance. It does not prove causation."
)
# =====================================
# STEP 10: STUDENT LEADERBOARD
# =====================================

st.divider()
st.header("🏆 Student Leaderboard")

# Rank students by average score
leaderboard = insights_summary.sort_values(
    by="average_score",
    ascending=False
).reset_index(drop=True)

leaderboard.insert(
    0,
    "Rank",
    range(1, len(leaderboard) + 1)
)

# Display Top 10 Students
st.subheader("🥇 Top 10 Performing Students")

st.dataframe(
    leaderboard.head(10).style.format({
        "average_score": "{:.1f}%",
        "attendance": "{:.1f}%"
    }),
    use_container_width=True,
    hide_index=True
)

# Display lowest performing students
st.subheader("📉 Students Needing Improvement")

st.dataframe(
    leaderboard.tail(10).sort_values(
        "average_score"
    ),
    use_container_width=True,
    hide_index=True
)
# =====================================
# STEP 10: DOWNLOAD REPORTS
# =====================================

st.divider()
st.header("📥 Download Student Reports")

col1, col2 = st.columns(2)

with col1:

    student_report = insights_summary.to_csv(
        index=False
    ).encode("utf-8-sig")

    st.download_button(
        label="📊 Download Performance Report",
        data=student_report,
        file_name="EduPulse_Performance_Report.csv",
        mime="text/csv",
        use_container_width=True
    )

with col2:

    dataset_report = filtered_df.to_csv(
        index=False
    ).encode("utf-8-sig")

    st.download_button(
        label="📁 Download Student Dataset",
        data=dataset_report,
        file_name="EduPulse_Student_Dataset.csv",
        mime="text/csv",
        use_container_width=True
    )
# =====================================
# STEP 11: DATA QUALITY & VALIDATION
# =====================================

st.divider()
st.header("🧪 Data Quality & Validation")

# Check missing values
missing_values = df.isnull().sum().sum()

# Check duplicate records
duplicate_records = df.duplicated().sum()

# Check invalid scores
invalid_scores = (
    (~df["score"].between(0, 100)).sum()
)

# Check invalid attendance
invalid_attendance = (
    (~df["attendance"].between(0, 100)).sum()
)

# Total records
total_records = len(df)

# Display quality metrics
col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Records",
    total_records
)

col2.metric(
    "Missing Values",
    missing_values
)

col3.metric(
    "Duplicate Records",
    duplicate_records
)

col4.metric(
    "Invalid Values",
    invalid_scores + invalid_attendance
)

# Validation Report
st.subheader("📋 Data Validation Report")

checks = {
    "Missing Values": missing_values == 0,
    "No Duplicate Records": duplicate_records == 0,
    "Scores Between 0 and 100": invalid_scores == 0,
    "Attendance Between 0 and 100": invalid_attendance == 0
}

for check_name, passed in checks.items():

    if passed:
        st.success(f"✅ {check_name}: Passed")
    else:
        st.error(f"❌ {check_name}: Failed")

# Overall Status
if all(checks.values()):
    st.success(
        "🎉 All data quality checks passed successfully!"
    )
else:
    st.warning(
        "Some data quality issues were detected. "
        "Please review the validation report."
    )
# =====================================
# STEP 9: DASHBOARD FOOTER
# =====================================

st.divider()

st.markdown("""
<div style="text-align: center; padding: 20px; color: #64748B;">

<h4 style="color: #172554;">🎓 EduPulse</h4>

<p>Student Performance Analytics Dashboard</p>

<p style="font-size: 12px;">
        Transforming Educational Data Into Meaningful Insights.
 </p>

 <p style="font-size: 11px;">
        Built with Python, Streamlit, Pandas & Plotly
 </p>

<p style="font-size: 11px;">
        © 2026 EduPulse. All Rights Reserved.
</p>

</div>
""", unsafe_allow_html=True)
