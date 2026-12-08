

from src.ingestion import process_pdf
from src.retrieval import retrieve_documents

# STEP 1: Process PDF
pdf_path = r"C:\Users\Shreyas\Downloads\Shreyas_Gowda_Canonical_Cover_Letter.pdf"

total_chunks = process_pdf(pdf_path)

print(f"Successfully processed {total_chunks} chunks!")

# STEP 2: Test retrieval
question = "What is this document about?"

results = retrieve_documents(question)

# STEP 3: Display retrieved results
print("\nRelevant information from PDF:")

for i, doc in enumerate(results):
    print(f"\nResult {i+1}:")
    print(doc.page_content)
