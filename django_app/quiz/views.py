import time

import requests
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from results.models import QuizResult
from users.models import UserProfile


FLASK_API_URL = 'http://localhost:5000'


def fetch_from_flask(endpoint, method='GET', payload=None):
    url = f"{FLASK_API_URL}{endpoint}"
    try:
        if method == 'GET':
            response = requests.get(url, timeout=5)
        else:
            response = requests.post(url, json=payload, timeout=8)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.ConnectionError:
        return None
    except requests.exceptions.Timeout:
        return None
    except requests.exceptions.RequestException:
        return None


@login_required
def quiz_list_view(request):
    data = fetch_from_flask('/api/quizzes/')
    quizzes = []

    if data is None:
        messages.warning(request, 'Quiz service is unavailable. Please start Flask API on port 5000.')
    else:
        quizzes = data.get('quizzes', [])

    return render(request, 'home.html', {'quizzes': quizzes})


@login_required
def take_quiz_view(request, quiz_id):
    data = fetch_from_flask(f'/api/quizzes/{quiz_id}/')
    if data is None:
        messages.error(request, 'Could not load quiz. Please check if Flask API is running.')
        return redirect('home')

    quiz = data.get('quiz')
    questions = data.get('questions', [])

    if not quiz:
        messages.error(request, 'Quiz not found.')
        return redirect('home')

    request.session['quiz_start_time'] = int(time.time())

    context = {
        'quiz': quiz,
        'questions': questions,
        'total_questions': len(questions),
    }
    return render(request, 'quiz/take_quiz.html', context)


@login_required
def submit_quiz_view(request):
    if request.method != 'POST':
        return redirect('home')

    quiz_id = request.POST.get('quiz_id')
    if not quiz_id:
        messages.error(request, 'Invalid quiz submission.')
        return redirect('home')

    answers = {}
    for key, value in request.POST.items():
        if key.startswith('question_') and value:
            question_id = key.replace('question_', '')
            answers[question_id] = value.lower()

    payload = {
        'quiz_id': int(quiz_id),
        'student_id': request.user.id,
        'student_name': request.user.username,
        'answers': answers,
    }

    result_data = fetch_from_flask('/api/quizzes/submit/', method='POST', payload=payload)
    if result_data is None:
        messages.error(request, 'Could not submit quiz right now. Please try again.')
        return redirect('home')

    result = QuizResult.objects.create(
        student=request.user,
        quiz_id=result_data['quiz_id'],
        quiz_title=result_data['quiz_title'],
        score=result_data['score'],
        total_questions=result_data['total'],
        percentage=result_data['percentage'],
        passed=result_data['passed'],
    )

    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    profile.total_quizzes_taken += 1
    profile.total_score += result_data['score']
    profile.save()

    start_time = request.session.get('quiz_start_time')
    end_time = int(time.time())
    time_taken_seconds = None
    if start_time:
        time_taken_seconds = max(end_time - int(start_time), 0)
    request.session.pop('quiz_start_time', None)

    breakdown_map = request.session.get('result_breakdowns', {})
    breakdown_map[str(result.id)] = {
        'breakdown': result_data.get('breakdown', []),
        'time_taken_seconds': time_taken_seconds,
    }
    request.session['result_breakdowns'] = breakdown_map

    messages.success(request, 'Quiz submitted successfully!')
    return redirect('result_detail', result_id=result.id)


@login_required
def leaderboard_view(request, quiz_id):
    data = fetch_from_flask(f'/api/leaderboard/{quiz_id}/')
    quiz_data = fetch_from_flask(f'/api/quizzes/{quiz_id}/')

    leaderboard = []
    quiz_title = 'Quiz Leaderboard'
    if data is None:
        messages.warning(request, 'Could not load leaderboard. Please ensure Flask API is running.')
    else:
        leaderboard = data

    if quiz_data and quiz_data.get('quiz'):
        quiz_title = quiz_data['quiz'].get('title', quiz_title)

    user_best = (
        QuizResult.objects.filter(student=request.user, quiz_id=quiz_id)
        .order_by('-percentage', '-score', '-taken_at')
        .first()
    )

    context = {
        'quiz_id': quiz_id,
        'quiz_title': quiz_title,
        'leaderboard': leaderboard,
        'user_best': user_best,
    }
    return render(request, 'quiz/leaderboard.html', context)
