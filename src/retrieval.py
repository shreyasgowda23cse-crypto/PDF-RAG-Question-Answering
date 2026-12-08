
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

from src.evaluation import evaluate_retrieval


def retrieve_documents(question, k=3, score_threshold=0.35):

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vectorstore = FAISS.load_local(
        "vectorstore/faiss_index",
        embeddings,
        allow_dangerous_deserialization=True
    )

    results = vectorstore.similarity_search_with_relevance_scores(
        question,
        k=k
    )

    filtered_documents = [
        document
        for document, score in results
        if score >= score_threshold
    ]

    print(f"Retrieved {len(filtered_documents)} relevant documents.")

    for document, score in results:
        print(f"Relevance score: {score:.4f}")

    return filtered_documents


def retrieve_and_evaluate(question, relevant_keywords):

    documents = retrieve_documents(question)

    evaluation = evaluate_retrieval(
        documents,
        relevant_keywords
    )

    return documents, evaluation
