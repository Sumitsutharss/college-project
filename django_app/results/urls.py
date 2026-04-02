from django.urls import path

from results.views import result_detail_view

urlpatterns = [
    path('result/<int:result_id>/', result_detail_view, name='result_detail'),
]
