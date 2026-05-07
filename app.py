import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ======================
# 1. PAGE CONFIG
# ======================
st.set_page_config(page_title="Instagram Data Dashboard", layout="wide")

st.title("📊 Instagram User Behavior Dashboard")

# ======================
# SIDEBAR
# ======================
st.sidebar.title("📌 Dashboard Menu")
st.sidebar.write("Instagram User Analytics")

# ======================
# 2. LOAD DATA
# ======================
@st.cache_data
def load_data():
    df = pd.read_csv("instagram_small.csv", nrows=500)
    return df

df = load_data()

# ======================
# 3. DATA OVERVIEW
# ======================
st.header("📄 Dataset Overview")

st.write("Shape:", df.shape)

st.write("Columns:", df.columns)

if st.checkbox("Show raw data"):
    st.dataframe(df)

# ======================
# STATISTICS
# ======================
if st.button("Show Statistics"):
    st.subheader("📊 Statistical Summary")
    st.write(df.describe())

# ======================
# 4. ENGAGEMENT ANALYSIS
# ======================
st.header("📈 User Engagement")

if "user_engagement_score" in df.columns:
    st.subheader("Engagement Score Distribution")
    
    st.bar_chart(df["user_engagement_score"])

    fig, ax = plt.subplots()
    df["user_engagement_score"].hist(ax=ax, bins=20)
    ax.set_xlabel("Engagement Score")
    ax.set_ylabel("Frequency")
    st.pyplot(fig)

# ======================
# 5. AGE ANALYSIS
# ======================
st.header("👤 Age Distribution")

if "age" in df.columns:
    st.bar_chart(df["age"])

    fig, ax = plt.subplots()
    df["age"].hist(ax=ax, bins=20)
    ax.set_xlabel("Age")
    ax.set_ylabel("Frequency")
    st.pyplot(fig)

# ======================
# 6. GENDER ANALYSIS
# ======================
st.header("⚧ Gender Distribution")

if "gender" in df.columns:
    st.bar_chart(df["gender"].value_counts())

# ======================
# 7. COUNTRY ANALYSIS
# ======================
st.header("🌍 Users by Country")

if "country" in df.columns:
    st.bar_chart(df["country"].value_counts().head(10))

# ======================
# 8. CONTENT PREFERENCES
# ======================
st.header("🎥 Content Preferences")

if "content_type_preference" in df.columns:
    st.subheader("Content Type Preference")
    st.bar_chart(df["content_type_preference"].value_counts())

if "preferred_content_theme" in df.columns:
    st.subheader("Preferred Content Theme")
    st.bar_chart(df["preferred_content_theme"].value_counts())

# ======================
# 9. ACTIVITY METRICS
# ======================
st.header("📊 Activity Metrics")

metrics = [
    "likes_given_per_day",
    "comments_written_per_day",
    "reels_watched_per_day",
    "stories_viewed_per_day",
    "time_on_feed_per_day"
]

for col in metrics:
    if col in df.columns:
        st.subheader(col)
        st.line_chart(df[col])

# ======================
# 10. CORRELATION HEATMAP
# ======================
st.header("🔥 Correlation Heatmap")

numeric_df = df.select_dtypes(include=np.number)

if not numeric_df.empty:
    corr = numeric_df.corr()

    fig, ax = plt.subplots(figsize=(10, 6))

    cax = ax.matshow(corr)

    plt.xticks(range(len(corr.columns)), corr.columns, rotation=90)
    plt.yticks(range(len(corr.columns)), corr.columns)

    fig.colorbar(cax)

    st.pyplot(fig)

# ======================
# 11. FULL DATASET
# ======================
with st.expander("📄 View Full Dataset"):
    st.dataframe(df)
