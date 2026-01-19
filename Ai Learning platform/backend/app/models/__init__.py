# This file makes the models directory a Python package
# and exposes all model classes for easy importing.

from .user import User
from .question import Question
from .pdf_document import PDFDocument
from .evaluation import Evaluation

__all__ = [
    "User",
    "Question",
    "PDFDocument",
    "Evaluation"
]
