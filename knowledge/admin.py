from django.contrib import admin
from .models import Topic, Keyword, Term, QuestionTerm

@admin.register(Topic)
class TopicAdmin(admin.ModelAdmin):
    list_display = ['name', 'subject', 'parent', 'order']
    list_filter = ['subject', 'parent']
    search_fields = ['name']
    ordering = ['subject', 'order']

@admin.register(Keyword)
class KeywordAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_at']
    search_fields = ['name']

@admin.register(Term)
class TermAdmin(admin.ModelAdmin):
    list_display = ['word', 'created_at']
    search_fields = ['word']

@admin.register(QuestionTerm)
class QuestionTermAdmin(admin.ModelAdmin):
    list_display = ['question', 'term']
    list_filter = ['term']
