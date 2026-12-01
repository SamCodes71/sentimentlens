import json

from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

from . import nlp
from .forms import TextForm
from .models import Analysis


def home(request):
    result = None
    form = TextForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        text = form.cleaned_data["text"]
        result = nlp.analyze(text)
        Analysis.objects.create(
            text=text,
            label=result["sentiment"]["label"],
            compound=result["sentiment"]["compound"],
            summary=result["summary"],
        )
    history = Analysis.objects.all()[:5]
    return render(request, "analyzer/home.html", {"form": form, "result": result, "history": history})


@csrf_exempt
@require_POST
def api_analyze(request):
    """POST {"text": "..."} -> JSON analysis."""
    try:
        text = json.loads(request.body).get("text", "").strip()
    except (json.JSONDecodeError, AttributeError):
        return JsonResponse({"error": "Invalid JSON"}, status=400)
    if len(text) < 5:
        return JsonResponse({"error": "'text' must be at least 5 characters"}, status=400)
    return JsonResponse(nlp.analyze(text))
