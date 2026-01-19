from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models import PDFDocument, Question
from app.services.pdf_extractor import PDFExtractorService
from app import db
import os
import json

pdf_bp = Blueprint('pdf', __name__)
pdf_extractor = PDFExtractorService()

@pdf_bp.route('/upload', methods=['POST'])
@jwt_required()
def upload_pdf():
    try:
        user_id = get_jwt_identity()
        
        if 'pdf' not in request.files:
            return jsonify({'error': 'No PDF file provided'}), 400
        
        pdf_file = request.files['pdf']
        
        if pdf_file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not pdf_file.filename.lower().endswith('.pdf'):
            return jsonify({'error': 'File must be a PDF'}), 400
        
        # Extract text from PDF
        extracted_text = pdf_extractor.extract_text(pdf_file)
        
        if not extracted_text or len(extracted_text.strip()) < 10:
            return jsonify({'error': 'Could not extract text from PDF or PDF is empty'}), 400
        
        # Extract questions
        questions = pdf_extractor.extract_questions(extracted_text)
        year_questions = pdf_extractor.extract_years_questions(extracted_text, years=10)
        
        # Save PDF document
        pdf_document = PDFDocument(
            filename=pdf_file.filename,
            content=extracted_text,
            extracted_questions=json.dumps({
                'general_questions': questions,
                'year_wise_questions': year_questions
            }),
            user_id=user_id
        )
        
        db.session.add(pdf_document)
        db.session.commit()
        
        # Create question entries for extracted questions
        for question_text in questions[:50]:  # Limit to 50 questions
            question = Question(
                content=question_text,
                question_type='pdf_based',
                source_pdf_id=pdf_document.id,
                user_id=user_id
            )
            db.session.add(question)
        
        db.session.commit()
        
        return jsonify({
            'id': pdf_document.id,
            'filename': pdf_document.filename,
            'upload_date': pdf_document.upload_date.isoformat(),
            'question_count': len(questions),
            'year_questions_count': sum(len(q) for q in year_questions.values()),
            'content_length': len(extracted_text)
        }), 201
        
    except Exception as e:
        return jsonify({'error': f'Error processing PDF: {str(e)}'}), 500

@pdf_bp.route('', methods=['GET'])
@jwt_required()
def get_user_pdfs():
    try:
        user_id = get_jwt_identity()
        pdfs = PDFDocument.query.filter_by(user_id=user_id)\
            .order_by(PDFDocument.upload_date.desc())\
            .all()
        
        pdf_list = []
        for pdf in pdfs:
            questions_data = json.loads(pdf.extracted_questions) if pdf.extracted_questions else {'general_questions': [], 'year_wise_questions': {}}
            pdf_list.append({
                'id': pdf.id,
                'filename': pdf.filename,
                'upload_date': pdf.upload_date.isoformat(),
                'general_questions_count': len(questions_data.get('general_questions', [])),
                'year_questions_count': len(questions_data.get('year_wise_questions', {})),
                'content_preview': pdf.content[:200] + '...' if pdf.content and len(pdf.content) > 200 else pdf.content
            })
        
        return jsonify({'pdfs': pdf_list})
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@pdf_bp.route('/<int:pdf_id>/questions', methods=['GET'])
@jwt_required()
def get_pdf_questions(pdf_id):
    try:
        user_id = get_jwt_identity()
        pdf_document = PDFDocument.query.filter_by(id=pdf_id, user_id=user_id).first()
        
        if not pdf_document:
            return jsonify({'error': 'PDF document not found'}), 404
        
        questions_data = json.loads(pdf_document.extracted_questions) if pdf_document.extracted_questions else {
            'general_questions': [],
            'year_wise_questions': {}
        }
        
        return jsonify(questions_data)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@pdf_bp.route('/<int:pdf_id>/generate-answer', methods=['POST'])
@jwt_required()
def generate_answer_from_pdf():
    try:
        user_id = get_jwt_identity()
        data = request.get_json()
        
        pdf_document = PDFDocument.query.filter_by(id=data['pdf_id'], user_id=user_id).first()
        
        if not pdf_document:
            return jsonify({'error': 'PDF document not found'}), 404
        
        ai_service = AIModelService()
        answer = ai_service.generate_answer(data['question'], pdf_document.content)
        
        return jsonify({
            'answer': answer,
            'source': 'pdf_content',
            'pdf_id': pdf_document.id
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500