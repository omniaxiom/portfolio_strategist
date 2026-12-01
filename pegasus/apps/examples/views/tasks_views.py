from django.http import HttpResponse
from django.views.decorators.http import require_POST

from ..tasks import progress_bar_task


@require_POST
def tasks_api(request):
    result = progress_bar_task.delay(5)
    return HttpResponse(result.task_id)
