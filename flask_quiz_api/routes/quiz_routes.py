import json

from flask import Blueprint, jsonify, request
from sqlalchemy import desc

from models import Question, Quiz, QuizAttempt, db


quiz_bp = Blueprint('quiz_api', __name__)


@quiz_bp.get('/api/quizzes/')
def get_quizzes():
    quizzes = Quiz.query.filter_by(is_active=True).all()
    payload = []

    for quiz in quizzes:
        question_count = Question.query.filter_by(quiz_id=quiz.id).count()
        item = quiz.to_dict()
        item['question_count'] = question_count
        payload.append(item)

    return jsonify({'quizzes': payload}), 200


@quiz_bp.get('/api/quizzes/<int:quiz_id>/')
def get_quiz_detail(quiz_id):
    quiz = Quiz.query.filter_by(id=quiz_id, is_active=True).first()
    if not quiz:
        return jsonify({'error': 'Quiz not found'}), 404

    questions = (
        Question.query.filter_by(quiz_id=quiz.id)
        .order_by(Question.order.asc(), Question.id.asc())
        .all()
    )

    return jsonify({
        'quiz': quiz.to_dict(),
        'questions': [question.to_dict(include_answer=False) for question in questions],
    }), 200


@quiz_bp.post('/api/quizzes/submit/')
def submit_quiz():
    payload = request.get_json(silent=True) or {}
    quiz_id = payload.get('quiz_id')
    student_id = payload.get('student_id')
    student_name = payload.get('student_name', f'Student {student_id}')
    answers = payload.get('answers', {})

    if not quiz_id or student_id is None:
        return jsonify({'error': 'quiz_id and student_id are required'}), 400

    quiz = Quiz.query.filter_by(id=quiz_id, is_active=True).first()
    if not quiz:
        return jsonify({'error': 'Quiz not found'}), 404

    questions = (
        Question.query.filter_by(quiz_id=quiz.id)
        .order_by(Question.order.asc(), Question.id.asc())
        .all()
    )

    if not questions:
        return jsonify({'error': 'No questions found for this quiz'}), 400

    score = 0
    breakdown = []

    for question in questions:
        selected_option = str(answers.get(str(question.id), '')).lower()
        is_correct = selected_option == question.correct_option.lower()
        if is_correct:
            score += 1

        breakdown.append(
            {
                'question_id': question.id,
                'question_text': question.question_text,
                'selected_option': selected_option,
                'correct_option': question.correct_option,
                'is_correct': is_correct,
                'explanation': question.explanation,
            }
        )

    total = len(questions)
    percentage = round((score / total) * 100, 2)
    passed = percentage >= quiz.pass_mark_percent

    attempt = QuizAttempt(
        quiz_id=quiz.id,
        student_id=int(student_id),
        student_name=student_name,
        score=score,
        total=total,
        percentage=percentage,
        passed=passed,
        breakdown_json=json.dumps(breakdown),
    )
    db.session.add(attempt)
    db.session.commit()

    result = {
        'quiz_id': quiz.id,
        'quiz_title': quiz.title,
        'score': score,
        'total': total,
        'percentage': percentage,
        'passed': passed,
        'pass_mark': quiz.pass_mark_percent,
        'attempt_id': attempt.id,
        'taken_at': attempt.taken_at.isoformat(),
        'breakdown': breakdown,
    }

    return jsonify(result), 200


@quiz_bp.get('/api/leaderboard/<int:quiz_id>/')
def get_leaderboard(quiz_id):
    quiz = Quiz.query.filter_by(id=quiz_id, is_active=True).first()
    if not quiz:
        return jsonify({'error': 'Quiz not found'}), 404

    attempts = (
        QuizAttempt.query.filter_by(quiz_id=quiz_id)
        .order_by(desc(QuizAttempt.percentage), desc(QuizAttempt.score), desc(QuizAttempt.taken_at))
        .limit(10)
        .all()
    )

    leaderboard = []
    for index, attempt in enumerate(attempts, start=1):
        leaderboard.append(
            {
                'rank': index,
                'student_id': attempt.student_id,
                'student_name': attempt.student_name,
                'score': attempt.score,
                'percentage': attempt.percentage,
                'taken_at': attempt.taken_at.strftime('%Y-%m-%d %H:%M:%S'),
            }
        )

    return jsonify(leaderboard), 200
