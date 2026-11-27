from typing import Any

import requests as rq
from django.conf import settings
from django.http import HttpRequest, JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_GET, require_POST

# Create your views here.


@require_GET
def get_last_earthquake(request: HttpRequest) -> dict[Any, Any]:
    url: str = f"https://api.boostr.cl/earthquake.json"

    data: dict[str, Any] = rq.request(
        method="GET",
        url=url,
        headers={"accept": "application/json"}
    ).json()

    return data


@require_GET
def get_recent_earthquakes(request: HttpRequest) -> dict[Any, Any]:
    url: str = f"https://api.boostr.cl/earthquakes/recent.json"

    data: dict[str, Any] = rq.request(
        method="GET",
        url=url,
        headers={"accept": "application/json"}
    ).json()

    return data


