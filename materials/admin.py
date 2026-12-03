from django.contrib import admin

from .models import Answer, Course, Material, Question


class AnswerInline(admin.TabularInline):
    model = Answer
    extra = 4


class QuestionAdmin(admin.ModelAdmin):
    inlines = [AnswerInline]


admin.site.register(Course)
admin.site.register(Material)
admin.site.register(Question, QuestionAdmin)
admin.site.register(Answer)
