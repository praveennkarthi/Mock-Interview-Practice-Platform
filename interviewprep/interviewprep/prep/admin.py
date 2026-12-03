from django.contrib import admin

from .models import AnswerRecord, Attempt, Category, Question


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name",)


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ("text", "category")
    list_filter = ("category",)
    search_fields = ("text", "keywords")


@admin.register(Attempt)
class AttemptAdmin(admin.ModelAdmin):
    list_display = ("category", "score", "created_at")


admin.site.register(AnswerRecord)
