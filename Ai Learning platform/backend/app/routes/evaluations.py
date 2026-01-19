from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models import Evaluation, Question
from app.services.ai_model import AIModelService
from app import db

evaluations_bp = Blueprint('evaluations', __name__)
ai_service = AIModelService()

@evaluations_bp.route('/evaluate', methods=['POST'])
@jwt_required()
def evaluate_answer():
    try:
        data = request.get_json()
        user_id = get_jwt_identity()
        
        if not data or not data.get('user_answer') or not data.get('correct_answer'):
            return jsonify({'error': 'User answer and correct answer are required'}), 400
        
        question_id = data.get('question_id')
        if question_id:
            question = Question.query.filter_by(id=question_id, user_id=user_id).first()
            if not question:
                return jsonify({'error': 'Question not found'}), 404
        
        evaluation_result = ai_service.evaluate_answer(
            data['user_answer'],
            data['correct_answer'],
            data.get('question')
        )
        
        evaluation = Evaluation(
            user_answer=data['user_answer'],
            ai_answer=data['correct_answer'],
            similarity_score=evaluation_result['similarity_score'],
            accuracy_percentage=evaluation_result['accuracy_percentage'],
            feedback=evaluation_result['feedback'],
            improvements=evaluation_result['improvements'],
            is_correct=evaluation_result['is_correct'],
            question_id=question_id,
            user_id=user_id
        )
        
        db.session.add(evaluation)
        db.session.commit()
        
        return jsonify({
            'evaluation': evaluation.to_dict(),
            'detailed_analysis': evaluation_result.get('detailed_analysis', {})
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@evaluations_bp.route('', methods=['GET'])
@jwt_required()
def get_user_evaluations():
    try:
        user_id = get_jwt_identity()
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        
        evaluations = Evaluation.query.filter_by(user_id=user_id)\
            .order_by(Evaluation.evaluated_at.desc())\
            .paginate(page=page, per_page=per_page, error_out=False)
        
        return jsonify({
            'evaluations': [e.to_dict() for e in evaluations.items],
            'total': evaluations.total,
            'pages': evaluations.pages,
            'current_page': page
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@evaluations_bp.route('/<int:evaluation_id>', methods=['GET'])
@jwt_required()
def get_evaluation(evaluation_id):
    try:
        user_id = get_jwt_identity()
        evaluation = Evaluation.query.filter_by(id=evaluation_id, user_id=user_id).first()
        
        if not evaluation:
            return jsonify({'error': 'Evaluation not found'}), 404
        
        return jsonify({'evaluation': evaluation.to_dict()})
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500