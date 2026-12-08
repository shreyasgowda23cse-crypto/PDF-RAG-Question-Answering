# RAG Evaluation System

<p align="center">

  **An intelligent Retrieval-Augmented Generation (RAG) system with retrieval evaluation and faithfulness checking.**

  Built using Python, LangChain, FAISS, Hugging Face and Ollama.

</p>

<p align="center">

  ![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)
  ![LangChain](https://img.shields.io/badge/LangChain-Framework-green)
  ![FAISS](https://img.shields.io/badge/FAISS-Vector_Search-orange)
  ![Ollama](https://img.shields.io/badge/Ollama-Local_LLM-black)
  ![Hugging Face](https://img.shields.io/badge/HuggingFace-Embeddings-yellow?logo=huggingface)

</p>

---

## Overview

The **RAG Evaluation System** is a document-based question-answering application that combines semantic search with Large Language Models (LLMs) to generate context-aware answers from uploaded documents.

Traditional LLMs can sometimes produce inaccurate or unsupported information. This project addresses that challenge by retrieving relevant document passages before generating an answer and incorporating evaluation mechanisms to assess retrieval quality and answer faithfulness.

The system uses FAISS for vector similarity search, Hugging Face sentence embeddings for semantic representation, and Ollama to run a locally hosted language model.

## Key Features

- **Document-Based Question Answering:** Ask natural-language questions about PDF documents.
- **Semantic Search:** Retrieve relevant document chunks using vector embeddings.
- **FAISS Vector Database:** Efficient similarity-based document retrieval.
- **Local LLM Integration:** Generate answers using Ollama without depending on a hosted LLM API.
- **Retrieval Evaluation:** Evaluate the relevance and quality of retrieved documents.
- **Faithfulness Evaluation:** Assess whether generated answers are supported by retrieved context.
- **Context-Grounded Generation:** Instruct the LLM to answer using retrieved document content only.
- **Fallback Handling:** Return a suitable response when relevant information cannot be retrieved.

## System Architecture

```mermaid
flowchart TD
    A[PDF Document] --> B[Document Loading]
    B --> C[Text Splitting]
    C --> D[Text Chunks]
    D --> E[Hugging Face Embeddings]
    E --> F[FAISS Vector Database]

    G[User Question] --> H[Semantic Retrieval]
    F --> H

    H --> I[Retrieved Documents]
    I --> J[Retrieval Evaluation]
    I --> K[Context Construction]

    K --> L[Ollama Local LLM]
    L --> M[Generated Answer]

    M --> N[Faithfulness Evaluation]
    N --> O[Final Response]
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| LangChain | Document processing and RAG integration |
| FAISS | Vector storage and similarity search |
| Hugging Face | Sentence embedding generation |
| Sentence Transformers | Semantic text representation |
| Ollama | Local LLM inference |
| Gemma 3 | Local language model |
| PyTorch | Machine learning model support |

## How It Works

### 1. Document Ingestion
The system accepts PDF documents and extracts their textual content for further processing.

### 2. Text Chunking
Extracted content is divided into smaller chunks to improve semantic retrieval and provide relevant context to the language model.

### 3. Embedding Generation
The project uses the `sentence-transformers/all-MiniLM-L6-v2` embedding model to convert text chunks into numerical vector representations.

### 4. Vector Storage
Generated embeddings are stored in a FAISS vector database for efficient similarity-based retrieval.

### 5. Semantic Retrieval
When a user submits a question, the system converts the query into an embedding and searches the FAISS database for relevant document chunks.

### 6. Answer Generation
Retrieved passages are combined into a context prompt and passed to the locally running Ollama model.

The model is instructed to answer strictly using the retrieved document context.

### 7. Evaluation
The system includes separate evaluation components:

- Retrieval evaluation to assess retrieved documents.
- Faithfulness evaluation to examine whether generated answers are supported by the provided context.

## Project Structure

```text
My_RAG_Project/
│
├── src/
│   ├── retrieval.py
│   └── evaluation.py
│
├── vectorstore/
│   └── faiss_index/
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

*Note: Update this tree if your actual repository contains additional modules or different filenames.*

## Installation and Setup

### Prerequisites

- Python 3.10 or later
- Ollama installed
- Git
- Sufficient RAM and disk space for local model execution

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd My_RAG_Project
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Ollama

Install Ollama and download the model:

```bash
ollama pull gemma3
```

Start Ollama:

```bash
ollama serve
```

If Ollama is already running as a background service, you do not need to start it again.

### 5. Run the Application

```bash
python main.py
```

## Example Usage

**Example question:**

```text
What is the main topic of this document?
```

**Example response:**

```text
The main topic of this document is the
Graduate Software Engineer – Open Source
and Linux opportunity at Canonical.
```

The generated response is based on the retrieved document context.

## Evaluation Components

The project separates retrieval and generation evaluation into dedicated components.

| Component | Responsibility |
|---|---|
| `retrieve_documents()` | Retrieves relevant document chunks |
| `evaluate_retrieval()` | Evaluates retrieval quality |
| `evaluate_faithfulness()` | Evaluates answer support against context |
| `generate_from_documents()` | Generates context-grounded answers |

## Engineering Concepts Demonstrated

- Retrieval-Augmented Generation (RAG)
- Semantic search and vector embeddings
- Vector database management
- Document processing and chunking
- Local LLM deployment
- Context-grounded prompting
- Retrieval quality evaluation
- LLM faithfulness evaluation
- Modular Python application design

## Future Improvements

- Add a web-based interface for document uploads and question answering.
- Introduce hybrid retrieval combining keyword and semantic search.
- Integrate cross-encoder reranking.
- Add quantitative retrieval metrics such as Precision@K and Recall@K.
- Improve faithfulness evaluation with automated benchmarking.
- Support multiple PDF documents and document collections.
- Add automated test cases and evaluation reports.

## Author

**Shreyas Gowda S M**

Computer Science and Engineering | AI/ML & Generative AI

- GitHub: https://github.com/shreyasgowda23cse-crypto
- LinkedIn: https://linkedin.com/in/shreyas-gowda-s-m-04b18a395

---

<p align="center">

  **Built to explore reliable, context-aware AI systems.**

</p>
