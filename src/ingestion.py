
import os
import glob

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings


def process_pdfs(folder_path="data"):

    pdf_files = glob.glob(os.path.join(folder_path, "*.pdf"))

    if not pdf_files:
        raise FileNotFoundError("No PDF files found in data folder.")

    all_documents = []

    for pdf_path in pdf_files:
        print(f"Loading: {os.path.basename(pdf_path)}")

        loader = PyPDFLoader(pdf_path)
        documents = loader.load()
        all_documents.extend([
    doc for doc in documents
    if len(doc.page_content.strip()) > 150
])

    if not all_documents:
        raise ValueError("No text found in PDFs.")

    print(f"Extracted {len(all_documents)} pages.")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1200,
        chunk_overlap=250
    )

    chunks = splitter.split_documents(all_documents)

    print(f"Created {len(chunks)} chunks.")

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    print("Generating embeddings...")

    vectorstore = FAISS.from_documents(chunks, embeddings)

    os.makedirs("vectorstore", exist_ok=True)
    vectorstore.save_local("vectorstore/faiss_index")

    print("Vector database saved successfully!")
    print(f"Processed {len(pdf_files)} PDFs.")

    return len(chunks)
