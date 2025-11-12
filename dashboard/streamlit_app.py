"""
streamlit_app.py
----------------
Interactive Streamlit dashboard for HR Attrition Analysis.
Run: streamlit run dashboard/streamlit_app.py
"""

import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="HR Attrition Dashboard", page_icon="👥", layout="wide")

DATA = Path(__file__).resolve().parents[1] / "data" / "processed" / "hr_cleaned.csv"

@st.cache_data
def load():
    return pd.read_csv(DATA)

df = load()

# Sidebar
st.sidebar.title("👥 HR Attrition")
st.sidebar.markdown("---")
depts = st.sidebar.multiselect("Department", sorted(df["Department"].unique()), default=sorted(df["Department"].unique()))
genders = st.sidebar.multiselect("Gender", sorted(df["Gender"].unique()), default=sorted(df["Gender"].unique()))
attrition_filter = st.sidebar.radio("Attrition Status", ["All", "Yes", "No"], index=0)

mask = df["Department"].isin(depts) & df["Gender"].isin(genders)
if attrition_filter != "All":
    mask &= df["Attrition"] == attrition_filter
filtered = df[mask]

# Header
st.title("👥 HR Employee Attrition Analysis Dashboard")
st.markdown("**Identify why employees leave and how to retain top talent**")
st.markdown("---")

# KPIs
k1, k2, k3, k4, k5 = st.columns(5)
attrition_rate = (filtered["Attrition"] == "Yes").mean() * 100
k1.metric("Total Employees", f"{len(filtered):,}")
k2.metric("Attrition Rate", f"{attrition_rate:.1f}%")
k3.metric("Avg Monthly Income", f"${filtered['MonthlyIncome'].mean():,.0f}")
k4.metric("Avg Age", f"{filtered['Age'].mean():.1f} yrs")
k5.metric("Avg Tenure", f"{filtered['YearsAtCompany'].mean():.1f} yrs")

st.markdown("---")

# Row 1
col1, col2 = st.columns(2)
with col1:
    dept_attr = filtered.groupby("Department")["AttritionFlag"].mean().reset_index()
    dept_attr["AttritionRate"] = dept_attr["AttritionFlag"] * 100
    fig = px.bar(dept_attr.sort_values("AttritionRate", ascending=False),
                 x="Department", y="AttritionRate",
                 title="Attrition Rate by Department (%)",
                 color="AttritionRate", color_continuous_scale="RdYlGn_r")
    st.plotly_chart(fig, use_container_width=True)

with col2:
    fig = px.box(filtered, x="Attrition", y="MonthlyIncome",
                 color="Attrition", title="Monthly Income vs Attrition",
                 color_discrete_map={"Yes": "#e74c3c", "No": "#2ecc71"})
    st.plotly_chart(fig, use_container_width=True)

# Row 2
col3, col4 = st.columns(2)
with col3:
    ot = filtered.groupby("OverTime")["AttritionFlag"].mean().reset_index()
    ot["Rate"] = ot["AttritionFlag"] * 100
    fig = px.bar(ot, x="OverTime", y="Rate", color="OverTime",
                 title="Attrition Rate: Overtime vs No Overtime",
                 color_discrete_map={"Yes": "#e74c3c", "No": "#2ecc71"})
    st.plotly_chart(fig, use_container_width=True)

with col4:
    fig = px.histogram(filtered, x="Age", color="Attrition", barmode="overlay",
                       title="Age Distribution by Attrition",
                       color_discrete_map={"Yes": "#e74c3c", "No": "#2ecc71"},
                       opacity=0.7)
    st.plotly_chart(fig, use_container_width=True)

# Satisfaction heatmap
st.subheader("Job Satisfaction vs Attrition by Department")
sat_pivot = filtered.pivot_table(values="AttritionFlag", index="Department",
                                  columns="JobSatisfactionLabel", aggfunc="mean") * 100
col_order = ["Low","Medium","High","Very High"]
sat_pivot = sat_pivot.reindex(columns=[c for c in col_order if c in sat_pivot.columns])
fig = px.imshow(sat_pivot, text_auto=".1f", color_continuous_scale="RdYlGn_r",
                title="Attrition Rate (%) by Department and Job Satisfaction")
st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.markdown("*Built with Python · Streamlit · Plotly | HR Analytics Portfolio — Anil*")
