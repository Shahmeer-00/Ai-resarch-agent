import streamlit as st

from agent import run_research

st.set_page_config(page_title="AI Research Agent", page_icon="🔎")
st.title("🔎 AI Research Agent")
st.write("Enter a topic. The agent searches the web and writes a report.")

# The API key comes from Streamlit secrets, never from the code
try:
        api_key = st.secrets["GEMINI_API_KEY"]
except (KeyError, FileNotFoundError):
        st.error("Add GEMINI_API_KEY in your app's Settings > Secrets.")
    st.stop()

topic = st.text_input("Research topic", placeholder="e.g. Solar energy in Pakistan")

if st.button("Write report", type="primary"):
    if not topic.strip():
        st.warning("Please enter a topic first.")
    else:
        with st.spinner("Researching... this can take a minute or two."):
            try:
                st.session_state.report = run_research(topic.strip(), api_key)
            except Exception as error:
                st.error(f"Something went wrong: {error}")

# session_state keeps the report on screen after clicking Download
if "report" in st.session_state:
    st.markdown(st.session_state.report)
    st.download_button(
        "Download report", st.session_state.report, file_name="report.md"
    )
