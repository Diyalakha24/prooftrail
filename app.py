"""ProofTrail web page. Run with: streamlit run app.py"""
from dataclasses import asdict
from pathlib import Path

import pandas as pd
import streamlit as st
from pypdf import PdfReader

from checker import CONFLICT, NOT_FOUND, SUPPORTED, check, train_model

SAMPLES = Path(__file__).parent / "sample_data"

st.set_page_config(page_title="ProofTrail", page_icon="🔎", layout="wide")


@st.cache_resource
def get_model():
    return train_model()


def read_file(file):
    if file.name.lower().endswith(".pdf"):
        return "\n".join(page.extract_text() or "" for page in PdfReader(file).pages)
    return file.read().decode("utf-8", errors="ignore")


st.title("🔎 ProofTrail")
st.write("Check whether a piece of writing is actually backed up by its sources.")

use_sample = st.toggle("Use the sample data", value=True)

sources = {}
if use_sample:
    path = SAMPLES / "source_report.txt"
    sources[path.name] = path.read_text(encoding="utf-8")
    default_draft = (SAMPLES / "draft_summary.txt").read_text(encoding="utf-8")
    st.caption(f"Source loaded: {path.name} (fictional example)")
    with st.expander("Read the source"):
        st.text(sources[path.name])
else:
    default_draft = ""
    uploads = st.file_uploader(
        "Upload your source documents",
        type=["txt", "md", "pdf"],
        accept_multiple_files=True,
    )
    for file in uploads:
        sources[file.name] = read_file(file)

draft = st.text_area("Writing to check", value=default_draft, height=180)

if st.button("Check my writing", type="primary"):
    results = check(draft, sources, get_model()) if draft.strip() else []
    if not results:
        st.warning("Add at least one readable source and some writing to check.")
        st.stop()

    verdicts = [r.verdict for r in results]
    col1, col2, col3 = st.columns(3)
    col1.metric("Supported", verdicts.count(SUPPORTED))
    col2.metric("Conflicts", verdicts.count(CONFLICT))
    col3.metric("Not found", verdicts.count(NOT_FOUND))

    boxes = {SUPPORTED: st.success, CONFLICT: st.error, NOT_FOUND: st.warning}
    for r in results:
        boxes[r.verdict](f"**{r.verdict}:** {r.sentence}")
        if r.evidence:
            st.caption(f"Evidence from {r.source}: “{r.evidence}”")
        st.caption(f"{r.reason} (model confidence {r.confidence:.0%})")

    table = pd.DataFrame([asdict(r) for r in results])
    st.download_button(
        "Download report (CSV)",
        table.to_csv(index=False),
        file_name="prooftrail_report.csv",
        mime="text/csv",
    )