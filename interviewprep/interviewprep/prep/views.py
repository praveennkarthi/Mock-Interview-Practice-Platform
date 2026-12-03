import random

from django.db.models import Avg, Count
from django.shortcuts import get_object_or_404, redirect, render

from .models import AnswerRecord, Attempt, Category, Question
from .scoring import evaluate

QUESTIONS_PER_QUIZ = 5


def home(request):
    categories = Category.objects.annotate(
        q_count=Count("questions", distinct=True),
        avg_score=Avg("attempts__score"),
    )
    return render(request, "prep/home.html", {"categories": categories})


def quiz(request, category_id):
    category = get_object_or_404(Category, pk=category_id)

    if request.method == "POST":
        ids = request.POST.getlist("question_ids")
        questions = list(Question.objects.filter(pk__in=ids, category=category))
        if not questions:
            return redirect("home")

        attempt = Attempt.objects.create(category=category)
        total = 0
        for q in questions:
            answer = request.POST.get(f"answer_{q.pk}", "").strip()
            score, matched, missed = evaluate(answer, q.keyword_list())
            AnswerRecord.objects.create(
                attempt=attempt,
                question=q,
                user_answer=answer,
                matched=",".join(matched),
                missed=",".join(missed),
                score=score,
            )
            total += score
        attempt.score = round(total / len(questions), 1)
        attempt.save()
        return redirect("result", attempt_id=attempt.pk)

    pool = list(category.questions.all())
    questions = random.sample(pool, min(QUESTIONS_PER_QUIZ, len(pool)))
    return render(request, "prep/quiz.html", {"category": category, "questions": questions})


def result(request, attempt_id):
    attempt = get_object_or_404(Attempt, pk=attempt_id)
    records = attempt.records.select_related("question")
    return render(request, "prep/result.html", {"attempt": attempt, "records": records})


def history(request):
    attempts = Attempt.objects.select_related("category")[:30]
    by_category = (
        Category.objects.filter(attempts__isnull=False)
        .annotate(avg_score=Avg("attempts__score"), tries=Count("attempts", distinct=True))
        .order_by("avg_score")
    )
    return render(request, "prep/history.html", {"attempts": attempts, "by_category": by_category})
