import streamlit as st

from src.preprocess import clean_text
from src.similarity import calculate_similarity
from src.report import generate_report


st.set_page_config(
    page_title="Plagiarism Detector",
    page_icon="📄",
    layout="wide"
)

st.title("📄 Plagiarism Detector Using String Matching Algorithms")

st.write(
    "Upload or paste two documents and check plagiarism percentage."
)

col1, col2 = st.columns(2)

with col1:
    original_text = st.text_area(
        "Original Document",
        height=300
    )

with col2:
    submitted_text = st.text_area(
        "Submitted Document",
        height=300
    )

if st.button("Check Plagiarism"):

    if original_text and submitted_text:

        clean_original = clean_text(original_text)
        clean_submitted = clean_text(submitted_text)

        similarity, matched_words = calculate_similarity(
            clean_original,
            clean_submitted
        )

        report_path = generate_report(
            similarity,
            matched_words
        )

        st.success(
            f"Plagiarism Percentage: {similarity}%"
        )

        st.progress(int(similarity))

        st.subheader("Matched Words")

        st.write(
            sorted(list(matched_words))
        )

        st.subheader("Report Location")

        st.code(report_path)

    else:
        st.warning(
            "Please enter both documents."
        )