from django.db import models
from core.models import BaseModel
from exams.models import Subject

class Question(BaseModel):
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='questions')
    number = models.IntegerField(help_text="문제 번호")
    text = models.TextField(help_text="문제 지문")
    answer = models.IntegerField(help_text="정답 번호 (1-4)")

    class Meta:
        ordering = ['number']

    def __str__(self):
        return f"Q{self.number}. {self.text[:20]}..."

class Choice(BaseModel):
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='choices')
    number = models.IntegerField()
    content = models.TextField()

    class Meta:
        ordering = ['number']

    def __str__(self):
        return f"{self.number}. {self.content[:20]}"

class Explanation(BaseModel):
    question = models.OneToOneField(Question, on_delete=models.CASCADE, related_name='explanation')
    full_text = models.TextField(help_text="전체 해설")
    choice_explanations = models.JSONField(default=dict, blank=True, help_text="선지별 해설 (JSON 형식)")

    def __str__(self):
        return f"Explanation for {self.question}"
