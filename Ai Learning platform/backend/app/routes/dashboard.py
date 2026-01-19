from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models import Evaluation, Question, PDFDocument

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/dashboard', methods=['GET'])
@jwt_required()
def dashboard_data():
    user_id = get_jwt_identity()

    total_questions = Question.query.filter_by(user_id=user_id).count()
    total_pdfs = PDFDocument.query.filter_by(user_id=user_id).count()
    total_evaluations = Evaluation.query.filter_by(user_id=user_id).count()

    return jsonify({
        "questions": total_questions,
        "pdfs": total_pdfs,
        "evaluations": total_evaluations
    }), 200
