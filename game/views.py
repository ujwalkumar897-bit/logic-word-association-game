import json, random
from django.http import JsonResponse, HttpResponseBadRequest
from django.shortcuts import render
QUESTIONS = [{"category":"animals","clue":"Barks and is often kept as a pet","answer":"dog","choices":["dog","cat","horse"]},{"category":"food","clue":"Yellow fruit often associated with monkeys","answer":"banana","choices":["apple","banana","grape"]},{"category":"science","clue":"Planet known as the Red Planet","answer":"mars","choices":["venus","mars","jupiter"]}]
def home(request): return render(request, "game/index.html")
def question(request):
    q = random.choice(QUESTIONS)
    return JsonResponse({k:v for k,v in q.items() if k != "answer"})
def answer(request):
    if request.method != "POST": return HttpResponseBadRequest("POST required")
    try: data = json.loads(request.body); q = next(x for x in QUESTIONS if x["clue"] == data["clue"])
    except (ValueError, KeyError, StopIteration): return HttpResponseBadRequest("Invalid question")
    return JsonResponse({"correct": str(data.get("answer", "")).lower() == q["answer"]})
