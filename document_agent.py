from PyPDF2 import PdfReader

def read_document(file):
    reader = PdfReader(file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text.lower()

def answer_from_doc(question, doc_text):
    if question.lower() in doc_text:
        return "Answer found in document"
    return None
