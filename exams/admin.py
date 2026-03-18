from django.contrib import admin
from .models import Exam, Subject

class SubjectInline(admin.TabularInline):
    model = Subject
    extra = 1

@admin.register(Exam)
class ExamAdmin(admin.ModelAdmin):
    list_display = ('year', 'round', 'name', 'created_at')
    list_filter = ('year', 'name')
    inlines = [SubjectInline]

@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ('name', 'exam', 'order')
    list_filter = ('exam',)
