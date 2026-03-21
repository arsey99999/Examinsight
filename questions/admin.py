from django.contrib import admin
from .models import Question, Choice, Explanation, QuestionTopic, QuestionKeyword, UserAttempt

class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 4
    max_num = 10

class ExplanationInline(admin.StackedInline):
    model = Explanation
    can_delete = False

class TopicInline(admin.TabularInline):
    model = QuestionTopic
    extra = 1

class KeywordInline(admin.TabularInline):
    model = QuestionKeyword
    extra = 2

@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ['id', 'subject', 'number', 'text_preview', 'difficulty']
    list_filter = ['subject', 'difficulty', 'topics']
    search_fields = ['text', 'search_text']
    inlines = [ChoiceInline, ExplanationInline, TopicInline, KeywordInline]
    
    # readonly_fields = ['question_hash'] # 필요시 활성화

    def text_preview(self, obj):
        return obj.text[:50]
    text_preview.short_description = "문제 지문 미리보기"

@admin.register(UserAttempt)
class UserAttemptAdmin(admin.ModelAdmin):
    list_display = ['user', 'question', 'selected_answer', 'is_correct', 'time_taken', 'created_at']
    list_filter = ['is_correct', 'user']
    readonly_fields = ['is_correct']
