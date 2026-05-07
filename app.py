import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ======================
# 1. PAGE CONFIG (PRETTIER)
# ======================
st.set_page_config(
    page_title="Instagram Analytics Dashboard",
    layout="wide",
    page_icon="📊"
)

# ======================
# HEADER
# ======================
st.title("📊 Instagram User Behavior Dashboard")
st.caption("Interactive analytics dashboard built with Streamlit")

# ======================
# SIDEBAR (CLEAN FILTERS)
# ======================
st.sidebar.title("📊 Dashboard Controls")
st.sidebar.caption("Filter and explore Instagram data")

st.sidebar.divider()
# ======================
# LOAD DATA (FAST VERSION)
# ======================
@st.cache_data
def load_data():
    df = pd.read_csv("instagram_small.csv", nrows=500)
    return df

df = load_data()

st.sidebar.success("Data loaded successfully")

# ======================
# QUICK STATS CARDS
# ======================
col1, col2, col3 = st.columns(3)

col1.metric("Rows", df.shape[0])
col2.metric("Columns", df.shape[1])

if "user_engagement_score" in df.columns:
    col3.metric("Avg Engagement", round(df["user_engagement_score"].mean(), 2))
else:
    col3.metric("Avg Engagement", "N/A")

st.divider()

# ======================
# DATA OVERVIEW
# ======================
st.subheader("📄 Dataset Overview")

with st.expander("Preview Data"):
    st.dataframe(df.head(20), use_container_width=True)

if st.button("📊 Show Statistics"):
    st.dataframe(df.describe(), use_container_width=True)

st.divider()

# ======================
# ENGAGEMENT
# ======================
st.subheader("📈 Engagement Analysis")

if "user_engagement_score" in df.columns:
    col1, col2 = st.columns(2)

    with col1:
        st.write("Distribution")
        st.bar_chart(df["user_engagement_score"])

    with col2:
        fig, ax = plt.subplots()
        df["user_engagement_score"].hist(ax=ax, bins=20)
        ax.set_title("Engagement Histogram")
        st.pyplot(fig)

st.divider()

# ======================
# AGE ANALYSIS
# ======================
st.subheader("👤 Age Analysis")

if "age" in df.columns:
    col1, col2 = st.columns(2)

    with col1:
        st.bar_chart(df["age"])

    with col2:
        fig, ax = plt.subplots()
        df["age"].hist(ax=ax, bins=20)
        ax.set_title("Age Distribution")
        st.pyplot(fig)

st.divider()

# ======================
# CATEGORY STYLE CHARTS
# ======================
def safe_bar(col_name, title):
    if col_name in df.columns:
        st.write(title)
        st.bar_chart(df[col_name].value_counts())

st.subheader("🌍 Demographics & Preferences")

col1, col2 = st.columns(2)

with col1:
    safe_bar("gender", "Gender Distribution")
    safe_bar("country", "Top Countries")

with col2:
    safe_bar("content_type_preference", "Content Type Preference")
    safe_bar("preferred_content_theme", "Content Theme Preference")

st.divider()

# ======================
# ACTIVITY METRICS (CLEANER)
# ======================
st.subheader("📊 Activity Metrics")

metrics = [
    "likes_given_per_day",
    "comments_written_per_day",
    "reels_watched_per_day",
    "stories_viewed_per_day",
    "time_on_feed_per_day"
]

selected_metric = st.selectbox("Choose metric to visualize", metrics)

if selected_metric in df.columns:
    st.line_chart(df[selected_metric])

st.divider()

# ======================
# HEATMAP (OPTIONAL)
# ======================
st.subheader("🔥 Correlation Heatmap")

if st.checkbox("Show Heatmap"):
    numeric_df = df.select_dtypes(include=np.number)

    if not numeric_df.empty:
        corr = numeric_df.corr()

        fig, ax = plt.subplots(figsize=(10, 5))
        cax = ax.matshow(corr)
        fig.colorbar(cax)

        ax.set_xticks(range(len(corr.columns)))
        ax.set_yticks(range(len(corr.columns)))
        ax.set_xticklabels(corr.columns, rotation=90)
        ax.set_yticklabels(corr.columns)

        st.pyplot(fig)

# ======================
# FOOTER
# ======================
st.caption("📌 Dashboard optimized for performance + visualization clarity")
