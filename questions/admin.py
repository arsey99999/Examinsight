from django.contrib import admin
from .models import Question, Choice, Explanation

class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 4

class ExplanationInline(admin.StackedInline):
    model = Explanation
    can_delete = False

@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ('subject', 'number', 'text', 'answer')
    list_filter = ('subject__exam', 'subject')
    search_fields = ('text',)
    inlines = [ChoiceInline, ExplanationInline]

@admin.register(Choice)
class ChoiceAdmin(admin.ModelAdmin):
    list_display = ('question', 'number', 'content')

@admin.register(Explanation)
class ExplanationAdmin(admin.ModelAdmin):
    list_display = ('question', 'full_text')
