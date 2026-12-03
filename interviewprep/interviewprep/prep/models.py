from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=50, unique=True)

    class Meta:
        verbose_name_plural = "categories"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Question(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="questions")
    text = models.CharField(max_length=300, unique=True)
    keywords = models.CharField(max_length=300, help_text="Comma separated keywords the answer should contain")
    model_answer = models.TextField()

    def __str__(self):
        return self.text

    def keyword_list(self):
        return [k.strip().lower() for k in self.keywords.split(",") if k.strip()]


class Attempt(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="attempts")
    created_at = models.DateTimeField(auto_now_add=True)
    score = models.FloatField(default=0)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.category} - {self.score}%"

    @property
    def verdict(self):
        if self.score >= 70:
            return "Strong"
        if self.score >= 40:
            return "Average"
        return "Needs work"

    @property
    def verdict_class(self):
        return self.verdict.split()[0]


class AnswerRecord(models.Model):
    attempt = models.ForeignKey(Attempt, on_delete=models.CASCADE, related_name="records")
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    user_answer = models.TextField(blank=True)
    matched = models.TextField(blank=True)
    missed = models.TextField(blank=True)
    score = models.FloatField(default=0)

    def matched_list(self):
        return [k for k in self.matched.split(",") if k]

    def missed_list(self):
        return [k for k in self.missed.split(",") if k]
