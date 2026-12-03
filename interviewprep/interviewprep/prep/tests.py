from django.test import TestCase
from django.urls import reverse

from .models import Attempt, Category, Question
from .scoring import evaluate


class ScoringTests(TestCase):
    def test_all_keywords_matched(self):
        score, matched, missed = evaluate("Lists are mutable but tuples are immutable", ["mutable", "immutable"])
        self.assertEqual(score, 100.0)
        self.assertEqual(missed, [])

    def test_partial_match(self):
        score, matched, missed = evaluate("a list is mutable", ["mutable", "immutable"])
        self.assertEqual(score, 50.0)
        self.assertEqual(missed, ["immutable"])

    def test_whole_word_only(self):
        score, _, _ = evaluate("we provide solutions", ["id"])
        self.assertEqual(score, 0.0)

    def test_empty_answer(self):
        score, _, _ = evaluate("", ["a", "b"])
        self.assertEqual(score, 0.0)


class FlowTests(TestCase):
    def setUp(self):
        self.cat = Category.objects.create(name="Python")
        self.q = Question.objects.create(
            category=self.cat, text="List vs tuple?", keywords="mutable, immutable", model_answer="x"
        )

    def test_home_loads(self):
        self.assertEqual(self.client.get(reverse("home")).status_code, 200)

    def test_quiz_submit_creates_attempt(self):
        url = reverse("quiz", args=[self.cat.pk])
        self.assertEqual(self.client.get(url).status_code, 200)
        resp = self.client.post(url, {"question_ids": [self.q.pk], f"answer_{self.q.pk}": "mutable and immutable"})
        attempt = Attempt.objects.get()
        self.assertEqual(attempt.score, 100.0)
        self.assertRedirects(resp, reverse("result", args=[attempt.pk]))
