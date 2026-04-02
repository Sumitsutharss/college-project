from flask import Blueprint, jsonify, request

from models import QuizAttempt


result_bp = Blueprint('result_api', __name__)


@result_bp.post('/api/results/')
def create_result():
    payload = request.get_json(silent=True) or {}

    required_fields = ['quiz_id', 'student_id', 'student_name', 'score', 'total', 'percentage', 'passed']
    missing_fields = [field for field in required_fields if field not in payload]
    if missing_fields:
        return jsonify({'error': f"Missing fields: {', '.join(missing_fields)}"}), 400

    attempt = QuizAttempt(
        quiz_id=payload['quiz_id'],
        student_id=payload['student_id'],
        student_name=payload['student_name'],
        score=payload['score'],
        total=payload['total'],
        percentage=payload['percentage'],
        passed=payload['passed'],
        breakdown_json=payload.get('breakdown_json', '[]'),
    )

    from models import db

    db.session.add(attempt)
    db.session.commit()

    return jsonify({'message': 'Result saved', 'attempt_id': attempt.id}), 201


@result_bp.get('/api/results/student/<int:student_id>/')
def student_results(student_id):
    attempts = QuizAttempt.query.filter_by(student_id=student_id).order_by(QuizAttempt.taken_at.desc()).all()
    return jsonify(
        {
            'results': [
                {
                    'attempt_id': item.id,
                    'quiz_id': item.quiz_id,
                    'score': item.score,
                    'total': item.total,
                    'percentage': item.percentage,
                    'passed': item.passed,
                    'taken_at': item.taken_at.strftime('%Y-%m-%d %H:%M:%S'),
                }
                for item in attempts
            ]
        }
    ), 200
