
import streamlit as st
import pandas as pd
import plotly.express as px

# ── Data ──────────────────────────────────────────────
data = {
    "Clinic": ["Clinic 1"]*12 + ["Clinic 2"]*12 + ["Clinic 3"]*12 + ["Clinic 4"]*12,
    "Doctor": ["Dr. Arif"]*12 + ["Dr. Sara"]*12 + ["Dr. Kamran"]*12 + ["Dr. Nadia"]*12,
    "Diagnosis": ["General"]*12 + ["Pediatrics"]*12 + ["Cardiology"]*12 + ["General"]*12,
    "Patients": [
        45,41,43,47,44,40,38,35,33,30,28,25,
        38,44,46,48,50,52,54,55,57,58,60,62,
        52,48,55,51,49,53,47,50,44,42,40,38,
        29,31,28,30,27,25,24,22,20,19,18,15
    ],
    "Revenue": [
        135000,122000,129000,141000,132000,120000,
        114000,105000,99000,90000,84000,75000,
        114000,132000,138000,144000,150000,156000,
        162000,165000,171000,174000,180000,186000,
        156000,144000,165000,153000,147000,159000,
        120000,110000,105000,98000,92000,85000,
        87000,93000,84000,90000,81000,75000,
        72000,66000,60000,57000,54000,45000
    ],
    "Repeat Visits": [
        18,15,17,19,16,14,13,11,10,9,8,7,
        22,28,29,31,33,35,36,38,39,40,42,44,
        19,17,18,16,15,17,12,11,10,9,8,7,
        9,11,8,10,7,6,6,5,4,4,3,3,
    ],
    "Month": [
        "Jan 2024","Feb 2024","Mar 2024","Apr 2024",
        "May 2024","Jun 2024","Jul 2024","Aug 2024",
        "Sep 2024","Oct 2024","Nov 2024","Dec 2024"
    ] * 4,
    "Month Number": list(range(1,13)) * 4
}

df = pd.DataFrame(data)

# ── Page Config ───────────────────────────────────────
st.set_page_config(page_title="Dr. Naveed Clinic Dashboard", layout="wide")
st.title("🏥 Dr. Naveed Khalil — Clinic Performance Dashboard")
st.markdown("**Peshawar Multi-Clinic Network | Jan 2024 – Dec 2024**")
st.divider()

# ── Sidebar Filters ───────────────────────────────────
st.sidebar.header("🔍 Filters")

clinics = ["All"] + sorted(df["Clinic"].unique().tolist())
selected_clinic = st.sidebar.selectbox("Select Clinic", clinics)

month_range = st.sidebar.slider(
    "Select Month Range",
    min_value=1, max_value=12,
    value=(1, 12),
    format="Month %d"
)

# ── Apply Filters ─────────────────────────────────────
filtered = df.copy()
if selected_clinic != "All":
    filtered = filtered[filtered["Clinic"] == selected_clinic]

filtered = filtered[
    (filtered["Month Number"] >= month_range[0]) &
    (filtered["Month Number"] <= month_range[1])
]

# ── KPI Cards ─────────────────────────────────────────
st.subheader("📊 Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

col1.metric("💰 Total Revenue", f"PKR {filtered['Revenue'].sum():,.0f}")
col2.metric("🧑‍⚕️ Total Patients", f"{filtered['Patients'].sum():,}")
col3.metric("🔁 Total Repeat Visits", f"{filtered['Repeat Visits'].sum():,}")
col4.metric("📅 Months Selected", f"{month_range[1] - month_range[0] + 1}")

st.divider()

# ── Charts ────────────────────────────────────────────
st.subheader("📈 Trends Over Time")

col_left, col_right = st.columns(2)

with col_left:
    fig_rev = px.line(
        filtered, x="Month", y="Revenue",
        color="Clinic", markers=True,
        title="Revenue Trend by Clinic",
        labels={"Revenue": "Revenue (PKR)"}
    )
    fig_rev.update_layout(xaxis_tickangle=-45)
    st.plotly_chart(fig_rev, use_container_width=True)

with col_right:
    fig_pat = px.line(
        filtered, x="Month", y="Patients",
        color="Clinic", markers=True,
        title="Patient Volume Trend by Clinic",
    )
    fig_pat.update_layout(xaxis_tickangle=-45)
    st.plotly_chart(fig_pat, use_container_width=True)

st.divider()

# ── Clinic Summary Table ──────────────────────────────
st.subheader("🏆 Clinic Comparison Summary")

summary = filtered.groupby("Clinic").agg(
    Doctor=("Doctor", "first"),
    Diagnosis=("Diagnosis", "first"),
    Total_Revenue=("Revenue", "sum"),
    Total_Patients=("Patients", "sum"),
    Total_Repeat_Visits=("Repeat Visits", "sum"),
    Avg_Monthly_Revenue=("Revenue", "mean"),
).reset_index()

summary["Retention Rate (%)"] = (
    (summary["Total_Repeat_Visits"] / summary["Total_Patients"]) * 100
).round(1)

summary["Total_Revenue"] = summary["Total_Revenue"].apply(lambda x: f"PKR {x:,.0f}")
summary["Avg_Monthly_Revenue"] = summary["Avg_Monthly_Revenue"].apply(lambda x: f"PKR {x:,.0f}")

st.dataframe(summary, use_container_width=True)

st.divider()
st.caption("Dashboard built for Dr. Naveed Khalil | Powered by Streamlit + Plotly")
