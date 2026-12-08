
from pypdf import PdfReader

pdf_path = r"C:\Users\Shreyas\Downloads\canonical_job_description.pdf"

reader = PdfReader(pdf_path)

# Extract actual job description (PDF pages 12 and 13)
selected_pages = [11, 12]

text = ""

for page_num in selected_pages:
    page_text = reader.pages[page_num].extract_text()
    if page_text:
        text += page_text + "\n\n"

with open("canonical_job_description.txt", "w", encoding="utf-8") as file:
    file.write(text)

print("Clean job description created!")
print("Characters extracted:", len(text))
print("\nPreview:\n")
print(text[:2000])
