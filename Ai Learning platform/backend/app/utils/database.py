from app import db
from app.models import User, Question, Evaluation, PDFDocument

def init_db():
    """Initialize the database with sample data"""
    try:
        db.create_all()
        
        # Create a sample user if none exists
        if not User.query.first():
            sample_user = User(
                username='demo',
                email='demo@example.com'
            )
            sample_user.set_password('password123')
            db.session.add(sample_user)
            db.session.commit()
            print("Sample user created: demo@example.com / password123")
            
    except Exception as e:
        print(f"Error initializing database: {e}")

def cleanup_old_data(days=30):
    """Clean up data older than specified days"""
    from datetime import datetime, timedelta
    
    cutoff_date = datetime.utcnow() - timedelta(days=days)
    
    try:
        # Delete old evaluations
        old_evaluations = Evaluation.query.filter(Evaluation.evaluated_at < cutoff_date).all()
        for evaluation in old_evaluations:
            db.session.delete(evaluation)
        
        db.session.commit()
        print(f"Cleaned up {len(old_evaluations)} old evaluations")
        
    except Exception as e:
        print(f"Error cleaning up old data: {e}")
        db.session.rollback()