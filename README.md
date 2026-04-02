# Online Quiz App

A beginner-friendly college project that combines **Django** for the main web app and **Flask** for a quiz microservice API.

## 1. Project Description

This app lets students register, log in, take quizzes, view detailed results, check leaderboard rankings, and review their quiz history. Django handles pages and authentication, while Flask serves quiz questions and scoring logic.

## 2. Tech Stack Used

- Django 4.2 (main app)
- Flask 3.x (quiz API)
- SQLite (separate DBs for Django and Flask)
- Bootstrap 5 (UI templates)
- requests (Django to Flask API calls)
- Flask-CORS (cross-origin support)

## 3. How To Setup And Run

### Step 1: Clone repo

```bash
git clone <your-repo-url>
cd online_quiz_app
```

### Step 2: Setup Django

```bash
cd django_app
pip install -r ../requirements_django.txt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

### Step 3: Setup Flask

Open another terminal:

```bash
cd flask_quiz_api
pip install -r requirements.txt
python seed_data.py
python app.py
```

### Step 4: Open browser

Go to:

```text
http://localhost:8000
```

## 4. Features List

- User registration, login, logout (Django auth)
- User profile with stats and attempt history
- Quiz listing and quiz-taking UI (Django templates)
- Countdown timer with auto-submit when time ends
- Flask-based quiz scoring with per-question breakdown
- Result detail page with pass/fail and explanations
- Leaderboard per quiz (top 10 attempts)
- Friendly error handling when Flask API is not running

## 5. Project Structure Explanation

```text
online_quiz_app/
|- django_app/              # Django project (templates + auth + pages)
|  |- config/               # Django settings and root URLs
|  |- users/                # Register/login/profile logic
|  |- quiz/                 # Quiz pages and Flask API calls
|  |- results/              # Result storage and result detail page
|  |- templates/            # Bootstrap templates
|- flask_quiz_api/          # Flask quiz microservice
|  |- routes/               # API blueprints
|  |- models.py             # Quiz, Question, Attempt models
|  |- seed_data.py          # Sample quiz/question seeding script
|- requirements_django.txt  # Django dependencies
|- README.md
```
