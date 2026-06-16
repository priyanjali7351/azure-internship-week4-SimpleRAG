import fitz  # PyMuPDF for PDF
from docx import Document #import lib for both pdf and docs


#extracting text form stored files 
def extract_text(file_bytes: bytes, filename: str) -> str: #regardless of the file type, text is always returned in a string format
    ext = filename.lower().split(".")[-1] #extracts the file extension

    if ext == "txt":
        return file_bytes.decode("utf-8", errors="ignore") #bytes->text

    elif ext == "pdf":
        doc = fitz.open(stream=file_bytes, filetype="pdf")
        text = ""
        for page in doc:
            text += page.get_text()
        return text

    elif ext == "docx":
        import io
        doc = Document(io.BytesIO(file_bytes))
        return "\n".join([para.text for para in doc.paragraphs])

    else:
        raise ValueError(f"Unsupported file type: {ext}")