from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models import User, Evaluation, Question, PDFDocument
from app import db
from datetime import datetime, timedelta
from sqlalchemy import func

analytics_bp = Blueprint("analytics", __name__)

# -----------------------------------------
# 🔹 Dashboard Analytics Overview
# -----------------------------------------
@analytics_bp.route('/dashboard', methods=['GET'])
@jwt_required()
def analytics_dashboard():
    user_id = get_jwt_identity()

    total_questions = Question.query.filter_by(user_id=user_id).count()
    total_pdfs = PDFDocument.query.filter_by(user_id=user_id).count()
    total_evaluations = Evaluation.query.filter_by(user_id=user_id).count()

    return jsonify({
        "questions": total_questions,
        "pdfs": total_pdfs,
        "evaluations": total_evaluations
    }), 200


# -----------------------------------------
# 🔹 Performance Trends (7, 30, 90 days)
# -----------------------------------------
@analytics_bp.route("/performance-trends", methods=["GET"])
@jwt_required()
def performance_trends():
    days = int(request.args.get("days", 30))
    user_id = get_jwt_identity()

    since_date = datetime.utcnow() - timedelta(days=days)

    # ✅ FIXED QUERY
    data = (
        db.session.query(
            func.date(Evaluation.evaluated_at).label("date"),
            func.avg(Evaluation.accuracy_percentage).label("avg_score")
        )
        .filter(Evaluation.user_id == user_id)
        .filter(Evaluation.evaluated_at >= since_date)
        .group_by(func.date(Evaluation.evaluated_at))
        .all()
    )

    response = [
        {"date": str(row.date), "score": float(row.avg_score)}
        for row in data
    ]

    return jsonify({"trends": response}), 200
