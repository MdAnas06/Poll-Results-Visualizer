import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Poll Results Visualizer", layout="wide")

# ----------------------------
# LOAD DATA
# ----------------------------
@st.cache_data
def load_data():
    return pd.read_csv("data/cleaned_poll_data.csv")

df = load_data()

st.title("📊 Poll Results Visualizer Dashboard")

# ----------------------------
# SIDEBAR FILTERS
# ----------------------------
st.sidebar.header("Filters")

region = st.sidebar.multiselect(
    "Select Region",
    options=df["Region"].unique(),
    default=df["Region"].unique()
)

gender = st.sidebar.multiselect(
    "Select Gender",
    options=df["Gender"].unique(),
    default=df["Gender"].unique()
)

age = st.sidebar.multiselect(
    "Select Age Group",
    options=df["Age_Group"].unique(),
    default=df["Age_Group"].unique()
)

# Filter data
filtered_df = df[
    (df["Region"].isin(region)) &
    (df["Gender"].isin(gender)) &
    (df["Age_Group"].isin(age))
]

# ----------------------------
# KPI SECTION
# ----------------------------
st.subheader("📌 Key Metrics")

col1, col2, col3 = st.columns(3)

total_responses = len(filtered_df)
top_choice = filtered_df["Choice"].value_counts().idxmax()
top_percent = (filtered_df["Choice"].value_counts(normalize=True).max()) * 100

col1.metric("Total Responses", total_responses)
col2.metric("Top Choice", top_choice)
col3.metric("Top %", f"{top_percent:.2f}%")

# ----------------------------
# BAR CHART
# ----------------------------
st.subheader("📊 Choice Distribution")

fig1, ax1 = plt.subplots()
filtered_df["Choice"].value_counts().plot(kind="bar", ax=ax1)
st.pyplot(fig1)

# ----------------------------
# PIE CHART
# ----------------------------
st.subheader("🥧 Vote Share")

fig2, ax2 = plt.subplots()
filtered_df["Choice"].value_counts().plot(kind="pie", autopct='%1.1f%%', ax=ax2)
ax2.set_ylabel("")
st.pyplot(fig2)

# ----------------------------
# REGION ANALYSIS
# ----------------------------
st.subheader("🌍 Region-wise Analysis")

region_chart = pd.crosstab(filtered_df["Region"], filtered_df["Choice"])
st.bar_chart(region_chart)

# ----------------------------
# HEATMAP
# ----------------------------
st.subheader("🔥 Region Percentage Heatmap")

fig3, ax3 = plt.subplots()
region_percent = pd.crosstab(
    filtered_df["Region"],
    filtered_df["Choice"],
    normalize="index"
) * 100

sns.heatmap(region_percent, annot=True, ax=ax3)
st.pyplot(fig3)

# ----------------------------
# INSIGHTS
# ----------------------------
st.subheader("🧠 Insights")

st.write(f"🏆 Leading Option: **{top_choice}**")
st.write(f"📊 Vote Share: **{top_percent:.2f}%**")
