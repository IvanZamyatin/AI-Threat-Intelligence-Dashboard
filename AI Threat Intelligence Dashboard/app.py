import streamlit as st
import pandas as pd
import plotly.express as px

from database import SessionLocal, Article

st.set_page_config(
    page_title="CyberWatch",
    layout="wide"
)

st.title("CyberWatch — AI Threat Intelligence Dashboard")


db = SessionLocal()
articles = db.query(Article).all()


data = []

for article in articles:
    data.append({
        "Title": article.title,
        "Category": article.category,
        "Summary": article.summary,
        "Link": article.link
    })


df = pd.DataFrame(data)

if df.empty:
    st.warning("No articles found. Run fetch_news.py first.")
    st.stop()


st.sidebar.header("Filters")

categories = st.sidebar.multiselect(
    "Threat Categories",
    options=df["Category"].unique(),
    default=df["Category"].unique()
)

filtered_df = df[df["Category"].isin(categories)]


st.subheader("Threat Distribution")

chart = px.pie(
    filtered_df,
    names="Category",
    title="Cyber Threat Categories"
)

st.plotly_chart(chart, use_container_width=True)


st.subheader("Threat Feed")

for _, row in filtered_df.iterrows():
    with st.container():
        st.markdown(f"### {row['Title']}")
        st.write(f"**Category:** {row['Category']}")
        st.write(row['Summary'])
        st.markdown(f"[Read Article]({row['Link']})")
        st.divider()