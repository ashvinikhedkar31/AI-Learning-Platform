from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models import Question, Evaluation
from app.services.ai_model import AIModelService
from app import db

questions_bp = Blueprint('questions', __name__)
ai_service = AIModelService()

@questions_bp.route('/ask', methods=['POST'])
@jwt_required()
def ask_question():
    try:
        data = request.get_json()
        user_id = get_jwt_identity()
        
        if not data or not data.get('question'):
            return jsonify({'error': 'Question is required'}), 400
        
        question = Question(
            content=data['question'],
            question_type=data.get('type', 'general'),
            category=data.get('category'),
            user_id=user_id
        )
        
        db.session.add(question)
        db.session.commit()
        
        # Get AI answer
        context = data.get('context')
        ai_answer = ai_service.generate_answer(data['question'], context)
        
        return jsonify({
            'question_id': question.id,
            'ai_answer': ai_answer,
            'question': question.to_dict()
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@questions_bp.route('', methods=['GET'])
@jwt_required()
def get_user_questions():
    try:
        user_id = get_jwt_identity()
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        
        questions = Question.query.filter_by(user_id=user_id)\
            .order_by(Question.created_at.desc())\
            .paginate(page=page, per_page=per_page, error_out=False)
        
        return jsonify({
            'questions': [q.to_dict() for q in questions.items],
            'total': questions.total,
            'pages': questions.pages,
            'current_page': page
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@questions_bp.route('/<int:question_id>', methods=['GET'])
@jwt_required()
def get_question(question_id):
    try:
        user_id = get_jwt_identity()
        question = Question.query.filter_by(id=question_id, user_id=user_id).first()
        
        if not question:
            return jsonify({'error': 'Question not found'}), 404
        
        return jsonify({'question': question.to_dict()})
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500