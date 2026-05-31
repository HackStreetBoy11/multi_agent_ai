import streamlit as st
from pipeline import run_research_pipeline

st.set_page_config(
    page_title="Multi-Agent Research Assistant",
    page_icon="🔍",
    layout="wide"
)

st.title("🔍 Multi-Agent Research Assistant")

st.markdown(
    """
Search Agent ➜ Reader Agent ➜ Writer Agent ➜ Critic Agent
"""
)

topic = st.text_input(
    "Research Topic",
    placeholder="Impact of war on stock market"
)

if st.button("Generate Report"):

    if not topic:
        st.warning("Please enter a topic")
        st.stop()

    progress = st.progress(0)

    with st.spinner("Running Agents..."):

        progress.progress(20)

        results = run_research_pipeline(topic)

        progress.progress(100)

    st.success("Research Complete!")

    tab1, tab2, tab3, tab4 = st.tabs(
        [
            "Search",
            "Reader",
            "Report",
            "Critique"
        ]
    )

    with tab1:
        st.subheader("Search Results")
        st.write(results["search_result"])

    with tab2:
        st.subheader("Reader Insights")
        st.write(results["reader_result"])

    with tab3:
        st.subheader("Research Report")
        st.markdown(results["report"])

    with tab4:
        st.subheader("Critique")
        st.markdown(results["critique"])