from app import db
from datetime import datetime

class Question(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.Text, nullable=False)
    question_type = db.Column(db.String(50), default='general')
    category = db.Column(db.String(100))
    source_pdf_id = db.Column(db.Integer, db.ForeignKey('pdf_document.id'))
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    evaluations = db.relationship('Evaluation', backref='question', lazy='dynamic', cascade='all, delete-orphan')
    
    def to_dict(self):
        return {
            'id': self.id,
            'content': self.content,
            'question_type': self.question_type,
            'category': self.category,
            'source_pdf_id': self.source_pdf_id,
            'user_id': self.user_id,
            'created_at': self.created_at.isoformat(),
            'evaluation_count': self.evaluations.count()
        }