from app import db
from datetime import datetime

class PDFDocument(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    filename = db.Column(db.String(255), nullable=False)
    content = db.Column(db.Text)
    extracted_questions = db.Column(db.Text)  # JSON string of questions
    upload_date = db.Column(db.DateTime, default=datetime.utcnow)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    
    questions = db.relationship('Question', backref='source_pdf', lazy='dynamic')
    
    def to_dict(self):
        return {
            'id': self.id,
            'filename': self.filename,
            'content_preview': self.content[:200] + '...' if self.content and len(self.content) > 200 else self.content,
            'upload_date': self.upload_date.isoformat(),
            'user_id': self.user_id,
            'question_count': self.questions.count()
        }