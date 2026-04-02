from django.urls import path

from quiz.views import leaderboard_view, quiz_list_view, submit_quiz_view, take_quiz_view

urlpatterns = [
    path('', quiz_list_view, name='home'),
    path('quiz/<int:quiz_id>/', take_quiz_view, name='take_quiz'),
    path('quiz/submit/', submit_quiz_view, name='submit_quiz'),
    path('quiz/<int:quiz_id>/leaderboard/', leaderboard_view, name='leaderboard'),
]
