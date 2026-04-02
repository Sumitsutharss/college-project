from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, render

from results.models import QuizResult


@login_required
def result_detail_view(request, result_id):
    result = get_object_or_404(QuizResult, id=result_id, student=request.user)

    breakdown_map = request.session.get('result_breakdowns', {})
    details = breakdown_map.get(str(result_id), {})
    breakdown = details.get('breakdown', [])
    time_taken_seconds = details.get('time_taken_seconds')

    context = {
        'result': result,
        'breakdown': breakdown,
        'time_taken_seconds': time_taken_seconds,
    }
    return render(request, 'results/result_detail.html', context)
