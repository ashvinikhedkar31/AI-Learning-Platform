from app import db
from datetime import datetime

class Evaluation(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_answer = db.Column(db.Text, nullable=False)
    ai_answer = db.Column(db.Text, nullable=False)
    similarity_score = db.Column(db.Float)
    accuracy_percentage = db.Column(db.Float)
    feedback = db.Column(db.Text)
    improvements = db.Column(db.Text)
    is_correct = db.Column(db.Boolean)

    # 🔥 THIS IS YOUR TIMESTAMP FIELD (USE THIS IN ANALYTICS)
    evaluated_at = db.Column(db.DateTime, default=datetime.utcnow)

    question_id = db.Column(db.Integer, db.ForeignKey('question.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)

    def to_dict(self):
        return {
            'id': self.id,
            'user_answer': self.user_answer,
            'ai_answer': self.ai_answer,
            'similarity_score': self.similarity_score,
            'accuracy_percentage': self.accuracy_percentage,
            'feedback': self.feedback,
            'improvements': self.improvements,
            'is_correct': self.is_correct,
            'evaluated_at': self.evaluated_at.isoformat(),
            'question_id': self.question_id,
            'user_id': self.user_id,
            'question_content': self.question.content if self.question else None
        }
