from ingestion.loader import load_file
from ingestion.chunker import chunk_text
from retrieval.vector_store import build_vector_store
from retrieval.hybrid_search import retrieve_chunks
from guards.safety import has_sufficient_evidence
from generation.generator import generate_test_cases


def run(query, uploaded_files):
    all_chunks = []
    for file in uploaded_files:
        text = load_file(file)
        chunks = chunk_text(text, file.name)
        all_chunks.extend(chunks)
    store = build_vector_store(all_chunks)
    retrieved = retrieve_chunks(query, store)

    if not has_sufficient_evidence(retrieved):
        return {
            "status": "ERROR",
            "message": "Not enough information in uploaded files."
        }

    context = "\n".join(c["content"] for c in retrieved)
    output = generate_test_cases(context, query)

    return {
        "status": "SUCCESS",
        "retrieved_chunks": len(retrieved),
        "output": output
    }
