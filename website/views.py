from typing import Any

from django.http import HttpRequest, HttpResponse, JsonResponse
from django.shortcuts import redirect, render
from django.views.decorators.http import require_GET

from earthquakeApi.views import get_last_earthquake, get_recent_earthquakes

# Create your views here.

@require_GET
def home(request: HttpRequest) -> HttpResponse:

    last_earthquake:    JsonResponse = get_last_earthquake(request=request)
    recent_earthquakes: JsonResponse = get_recent_earthquakes(request=request)

    context: dict[str, Any] = {
        "last_earthquake":    last_earthquake,
        "recent_earthquakes": recent_earthquakes,
    }

    return render(
        request       = request,
        template_name = "home.html",
        context       = context
    )
