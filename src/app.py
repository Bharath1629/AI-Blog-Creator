import streamlit as st
from trend_finder import retrieve_top_news
from content_generator import content_summary_generation, creative_content_refine

st.set_page_config(page_title="AI Blog Post Generator", layout="wide")

st.title("AI-Powered Blog Post Generator")
st.markdown("---")

st.sidebar.header("Controls")
keyword = st.sidebar.text_input("Enter a keyword to find trending news:")

if st.sidebar.button("Generate Blog Post"):
    if keyword:
        with st.spinner("Finding trending news..."):
            trend_title, trend_description = retrieve_top_news(keyword)
        
        if trend_title and trend_description:
            st.success("Found a trending article!")
            st.subheader("News Article:")
            st.write(f"**Title:** {trend_title}")
            st.write(f"**Description:** {trend_description}")
            st.markdown("---")

            with st.spinner("Generating news summary..."):
                news_summary = content_summary_generation(trend_title, trend_description)
            st.info("News summary generated.")
            
            with st.spinner("Crafting the creative blog post..."):
                blog_response = creative_content_refine(news_summary)
            
            st.subheader("Generated Blog Post:")
            st.markdown(blog_response)
        else:
            st.error("Could not find any news for the given keyword. Please try another.")
    else:
        st.warning("Please enter a keyword.")
