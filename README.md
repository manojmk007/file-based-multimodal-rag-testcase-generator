# 📄 File-Based Multimodal RAG – Test Case Generator

## Overview
This project is a file-based multimodal Retrieval-Augmented Generation (RAG) system that automatically generates software test cases from uploaded documents.

The system retrieves relevant content from uploaded files and generates grounded, structured test cases using an LLM, with safety checks to prevent hallucination.

---

## ✨ Key Features
- 📂 File-based knowledge ingestion
- 🧠 Retrieval-Augmented Generation (RAG)
- 🧪 Automatic test case generation
- 🖼️ Multimodal support (PDF, DOCX, Markdown, Images via OCR)
- 🛡️ Hallucination prevention
- 📊 Structured JSON output
- 🖥️ Streamlit UI

---

## 🏗️ Architecture

Upload Files  
↓  
Text / OCR Extraction  
↓  
Chunking  
↓  
Vector Indexing (FAISS)  
↓  
Relevant Chunk Retrieval  
↓  
Safety Checks  
↓  
LLM Test Case Generation  

---

## 📁 Supported File Types

| File Type | Supported |
|----------|----------|
| PDF | ✅ |
| DOCX | ✅ |
| Markdown / TXT | ✅ |
| Images (PNG / JPG) | ✅ (OCR) |

---

## 🧠 How It Works

1. User uploads documents or images
2. Text is extracted (OCR for images)
3. Text is chunked into overlapping segments
4. Chunks are embedded and indexed
5. Relevant chunks are retrieved based on query
6. Safety checks validate evidence
7. LLM generates structured test cases

---

## 🧪 Output Format

Generated test cases include:
- Use Case Title
- Preconditions
- Test Data
- Steps
- Expected Results
- Negative Cases
- Boundary Cases

---

## 🖥️ UI
Built using Streamlit for easy interaction:
- Upload documents
- Enter queries
- View retrieved chunks
- View generated test cases

---

## 🛡️ Safety Guards
- Blocks hallucination
- Refuses to answer if context is insufficient
- Uses retrieved evidence only

---

## 🧰 Tech Stack
- Python
- Streamlit
- FAISS
- Gemini / OpenAI (pluggable)
- Tesseract OCR
- LangChain

---

## 🚀 Run Locally

```bash
git clone <repo-url>
cd file-based-multimodal-rag-testcase-generator
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
set GOOGLE_API_KEY=your_api_key
streamlit run ui/app.py

📂 Project Structure
.
├── ingestion/
├── retrieval/
├── generation/
├── guards/
├── ui/
├── run.py
├── requirements.txt
└── README.md

🎯 Why This Project

Demonstrates:

Practical RAG implementation

Multimodal document handling

AI safety & grounding

Real-world QA automation use case

👤 Author

Manoj Kumar
B.Tech – CSE (AI & Data Science)

📌 Summary

A file-based multimodal RAG system that generates grounded QA test cases from documents with built-in safety.