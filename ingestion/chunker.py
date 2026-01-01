from langchain.text_splitter import RecursiveCharacterTextSplitter
import hashlib

def chunk_text(text, source):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=300,  
        chunk_overlap=50     
    )

    chunks = splitter.split_text(text)
    results = []

    for chunk in chunks:
        chunk_id = hashlib.md5(chunk.encode()).hexdigest()
        results.append({
            "id": chunk_id,
            "content": chunk,
            "source": source
        })

    return results
