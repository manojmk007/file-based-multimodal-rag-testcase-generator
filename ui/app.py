import sys
import os
import streamlit as st
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from run import run
st.set_page_config(
    page_title="File-Based Multimodal RAG",
    layout="wide"
)

st.title("📄 File-Based Multimodal RAG – Test Case Generator")
st.caption("Upload documents and automatically generate test cases using RAG + LLM")
uploaded_files = st.file_uploader(
    "Upload your docs (PDF, DOCX, Markdown, Images)",
    type=["pdf", "docx", "md", "png", "jpg", "jpeg"],
    accept_multiple_files=True
)
query = st.text_input(
    "Enter your query:",
    placeholder="Create use cases for user signup"
)
if st.button("🚀 Generate Test Cases", use_container_width=True):

    if not uploaded_files:
        st.warning("⚠️ Please upload at least one document.")
    
    elif not query.strip():
        st.warning("⚠️ Please enter a query.")
    
    else:
        with st.spinner("Running RAG pipeline (ingestion → retrieval → generation)..."):
            result = run(query, uploaded_files)
        st.subheader("✅ Generated Output")

        if result.get("status") == "SUCCESS":
            st.success(f"Retrieved {result['retrieved_chunks']} relevant chunks")

            output = result.get("output", {})
            if isinstance(output, dict) and "test_cases" in output:
                for tc in output["test_cases"]:
                    with st.expander(f"🧪 {tc.get('id', 'Test Case')} – {tc.get('title', '')}"):
                        st.markdown("**Steps:**")
                        for step in tc.get("steps", []):
                            st.write(f"- {step}")

                        st.markdown("**Expected Result:**")
                        st.success(tc.get("expected_result", ""))
            else:
                # fallback (raw JSON)
                st.json(output)

        else:
            st.error(result.get("message", "Unknown error occurred"))
