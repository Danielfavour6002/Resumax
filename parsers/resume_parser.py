import PyPDF2
from docx import Document
from pathlib import Path

class ResumeParser:
    def __init__(self):
        # We can store supported formats here
        self.supported_formats = [".pdf", ".docx"]

    def parse(self, file_path: str) -> str:
        """Main entry point: decides which private method to call."""
        path = Path(file_path)
        extension = path.suffix.lower()

        if extension == ".pdf":
            return self._extract_pdf(path)
        elif extension == ".docx":
            return self._extract_docx(path)
        else:
            print(f"Unsupported format: {extension}")
            return ""

    def _extract_pdf(self, file_path: Path) -> str:
        text = ""
        try:
            with open(file_path, "rb") as file:
                pdf_reader = PyPDF2.PdfReader(file)
                for page in pdf_reader.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"
        except Exception as e:
            print(f"Error reading PDF {file_path}: {e}")
        return text.strip()

    def _extract_docx(self, file_path: Path) -> str:
        try:
            doc = Document(file_path)
            return "\n".join(para.text for para in doc.paragraphs).strip()
        except Exception as e:
            print(f"Error reading DOCX {file_path}: {e}")
            return ""
parser = ResumeParser()
resume_text = parser.parse("C:\\Users\\USER\Downloads\\resume_screening_system\\Markdown to PDF.pdf")
print(resume_text)