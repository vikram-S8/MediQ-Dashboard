import streamlit as st
import pandas as pd
import plotly.express as px

from ai_engine import build_context
from local_ai_client import ask_local_ai

st.set_page_config(page_title="AI Hospital Dashboard", layout="wide")

st.title("🏥 AI Powered Hospital Operations Dashboard")

# Load dataset
df = pd.read_csv("data/hospital data.csv")

# Detect resolution column
resolution_col = None
for col in df.columns:
    if "resolve" in col.lower():
        resolution_col = col

# ================= KPI SECTION =================

total = len(df)

pending = df[df["Status"] == "Pending"].shape[0]

resolved = df[df["Status"] == "Resolved"].shape[0]

if resolution_col:
    avg_time = df[resolution_col].mean()
else:
    avg_time = 0

emergency = df[df["Priority"] == "High"].shape[0]

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Total Requests", total)
col2.metric("Pending", pending)
col3.metric("Resolved", resolved)
col4.metric("Avg Resolution Time", f"{avg_time:.1f}")
col5.metric("Emergency Cases", emergency)

st.divider()

# ================= CHARTS =================

st.subheader("📊 Operational Analytics")

col1, col2 = st.columns(2)

# Department workload
dept = df["Department"].value_counts().reset_index()
dept.columns = ["Department", "Requests"]

fig1 = px.bar(
    dept,
    x="Department",
    y="Requests",
    color="Requests",
    title="Department Workload Distribution"
)

col1.plotly_chart(fig1, use_container_width=True)

# Staff workload
staff = df["Staff"].value_counts().reset_index()
staff.columns = ["Staff", "Cases"]

fig2 = px.bar(
    staff,
    x="Staff",
    y="Cases",
    color="Cases",
    title="Staff Workload Distribution"
)

col2.plotly_chart(fig2, use_container_width=True)

# Priority Distribution
priority = df["Priority"].value_counts().reset_index()
priority.columns = ["Priority", "Cases"]

fig3 = px.pie(
    priority,
    names="Priority",
    values="Cases",
    title="Case Priority Distribution"
)

st.plotly_chart(fig3, use_container_width=True)

# Peak hour detection
if "Hour" in df.columns:

    hourly = df.groupby("Hour").size().reset_index(name="Requests")

    fig4 = px.line(
        hourly,
        x="Hour",
        y="Requests",
        markers=True,
        title="Hospital Request Peak Hours"
    )

    st.plotly_chart(fig4)

# Resolution time by department
if resolution_col:

    dept_time = df.groupby("Department")[resolution_col].mean().reset_index()

    fig5 = px.bar(
        dept_time,
        x="Department",
        y=resolution_col,
        title="Average Resolution Time by Department"
    )

    st.plotly_chart(fig5)

st.divider()

# ================= DATASET VIEW =================

st.subheader("Dataset Overview")

st.write("Columns:", list(df.columns))

st.dataframe(df.head())

st.divider()

# ================= AI INSIGHTS =================

st.subheader("🤖 AI Operational Insights")

if st.button("Generate AI Insights"):

    context = build_context(df)

    insights = ask_local_ai(context, "Provide operational insights and recommendations.")

    st.success("AI Analysis Complete")

    st.write(insights)

st.divider()

# ================= AI CHAT =================

st.subheader("💬 Ask AI about Hospital Operations")

question = st.text_input("Ask anything about hospital performance")

if question:

    context = build_context(df)

    answer = ask_local_ai(context, question)

    st.write(answer)
