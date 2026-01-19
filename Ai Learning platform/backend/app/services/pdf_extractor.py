import PyPDF2
import re
from datetime import datetime

class PDFExtractorService:
    def __init__(self):
        self.question_patterns = [
            r'(?:Q|Question)\s*\d*[.:]\s*(.*?\?)',
            r'\d+\.\s*(.*?\?)',
            r'^[A-Z][^?.]*\?',
            r'(?:a\)|b\)|c\)|d\))\s*(.*?\?)'  # Multiple choice questions
        ]
    
    def extract_text(self, pdf_file):
        try:
            pdf_reader = PyPDF2.PdfReader(pdf_file)
            text = ""
            for page in pdf_reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
            return text
        except Exception as e:
            raise Exception(f"Error reading PDF: {str(e)}")
    
    def extract_questions(self, text):
        questions = []
        for pattern in self.question_patterns:
            matches = re.finditer(pattern, text, re.MULTILINE | re.IGNORECASE)
            for match in matches:
                question_text = match.group(1) if match.groups() else match.group(0)
                if question_text and len(question_text.strip()) > 10:
                    clean_question = self.clean_question_text(question_text.strip())
                    if clean_question:
                        questions.append(clean_question)
        
        return list(set(questions))[:50]
    
    def extract_years_questions(self, text, years=10):
        current_year = datetime.now().year
        year_questions = {}
        
        for year in range(current_year - years + 1, current_year + 1):
            year_pattern = rf'{year}.*?\n(.*?)(?=\n{year+1}|\n\d{{4}}|\Z)'
            matches = re.finditer(year_pattern, text, re.DOTALL | re.IGNORECASE)
            
            year_content = ""
            for match in matches:
                year_content += match.group(0) + "\n"
            
            if year_content:
                questions = self.extract_questions(year_content)
                if questions:
                    year_questions[str(year)] = questions
        
        return year_questions
    
    def clean_question_text(self, text):
        # Remove common prefixes and clean up text
        text = re.sub(r'^(Q|Question)\s*\d*[.:]\s*', '', text, flags=re.IGNORECASE)
        text = re.sub(r'^\d+[\.\)]\s*', '', text)
        text = text.strip()
        
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text)
        
        return text if len(text) >= 10 else None