import streamlit as st
from src.transcript import get_transcript
from src.summarizer import summarize_text

st.title("🎥 YouTube Video Summarizer")

url = st.text_input("Enter YouTube Video URL")

if st.button("Generate Summary"):
    transcript = get_transcript(url)
    summary = summarize_text(transcript)

    st.subheader("Summary")
    st.write(summary)