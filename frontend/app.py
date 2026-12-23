import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from audit_engine.llm_explainer import explain_audit_results

import streamlit as st
import json

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from main import (
    run_dataset_audit,
    run_python_audit,
    run_notebook_audit
)

def calculate_quality_score(results):
    score = 100

    for issue in results:
        if issue.get("severity") == "Warning":
            score -= 10

        elif issue.get("severity") == "Error":
            score -= 20

    return max(0, score)

def assess_risk(results):

    risk_summary = {
        "High": 0,
        "Medium": 0,
        "Low": 0
    }

    for issue in results:

        if issue.get("severity") == "Error":
            risk_summary["High"] += 1

        elif issue.get("severity") == "Warning":
            risk_summary["Medium"] += 1

    if not results:
        risk_summary["Low"] = 1

    return risk_summary

st.set_page_config(
    page_title="AI Data Science Project Auditor",
    page_icon="🔍",
    layout="wide"
)

st.title("🔍 AI Data Science Project Auditor")

st.markdown(
    """
    ### Intelligent auditing for Data Science projects

    Upload your datasets, Python files, or Jupyter Notebooks
    to detect issues, assess project quality, and receive
    AI-powered recommendations.
    """
)

st.divider()

st.header("📁 Upload Your Project")

st.caption(
    "Supported formats: CSV, Excel, Python and Jupyter Notebook"
)

uploaded_file = st.file_uploader(
    "Choose a file to audit",
    type=["csv", "xlsx", "py", "ipynb"]
)
if uploaded_file is not None:
    UPLOAD_DIR = PROJECT_ROOT / "uploads"
    UPLOAD_DIR.mkdir(exist_ok=True)

    file_path = UPLOAD_DIR / Path(uploaded_file.name).name

    file_path.write_bytes(uploaded_file.getbuffer())

    st.success("File saved successfully!")
if st.button("Run Audit"):
        file_extension = file_path.suffix.lower()

        if file_extension in [".csv", ".xlsx"]:
            results = run_dataset_audit(str(file_path))

        elif file_extension == ".py":
            results = run_python_audit(str(file_path))

        elif file_extension == ".ipynb":
            results = run_notebook_audit(str(file_path))
        quality_score = calculate_quality_score(results)
        ai_explanation = explain_audit_results(results)
        st.divider()
        st.header("📊 Audit Dashboard")

        st.metric(
            label="Audit Quality Score",
            value=f"{quality_score}/100"
        )
        total_issues = len(results)

        warnings = sum(
            1 for issue in results
            if issue.get("severity") == "Warning"
        )

        errors = sum(
            1 for issue in results
            if issue.get("severity") == "Error"
        )

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Issues", total_issues)
        col2.metric("Warnings", warnings)
        col3.metric("Errors", errors)

        risk_summary = assess_risk(results)

        st.subheader("Risk Assessment")

        risk_col1, risk_col2, risk_col3 = st.columns(3)

        risk_col1.metric("High Risk", risk_summary["High"])
        risk_col2.metric("Medium Risk", risk_summary["Medium"])
        risk_col3.metric("Low Risk", risk_summary["Low"])

        st.subheader("Audit Results")

        st.subheader("🔎 Audit Findings")

        if results:
            for index, finding in enumerate(results, start=1):

                with st.expander(
                    f"Finding {index}: {finding.get('type', 'Issue')}"
                ):
                    st.write("**Severity:**", finding.get("severity", "N/A"))
                    st.write("**Column:**", finding.get("column", "N/A"))
                    st.write("**Count:**", finding.get("count", "N/A"))

        else:
            st.success("No issues found! Your project passed the audit.")

        report_data = {
    "quality_score": quality_score,
    "risk_assessment": risk_summary,
    "audit_findings": results,
    "ai_explanation": ai_explanation if results else "No issues found."
}



        report_json = json.dumps(report_data, indent=4)
        st.divider()
        st.subheader("📝 TL;DR Summary")

        if results:
            summary_items = [
                f"{finding.get('type')} in {finding.get('column', 'the dataset')}"
                for finding in results
            ]

            tldr_summary = (
                f"Your project has {len(results)} issues: "
                + ", ".join(summary_items)
                + ". Review and fix these issues before model training."
            )

            st.info(tldr_summary)

        else:
            st.success("No issues detected. Your project passed the audit!")

        st.subheader("🤖 AI-Powered Explanation")

        if results:
            st.markdown(ai_explanation)
        else:
            st.success("No issues detected. Your project looks good!")

        st.download_button(
            label="Download Audit Report",
            data=report_json,
            file_name="audit_report.json",
            mime="application/json"
        )    

        st.success("File uploaded successfully!")

        st.write("Uploaded file:", uploaded_file.name)