from django.db import models
from core.models import BaseModel

class Topic(BaseModel):
    subject = models.ForeignKey('exams.Subject', on_delete=models.CASCADE, related_name='topics')
    parent = models.ForeignKey('self', on_delete=models.SET_NULL, null=True, blank=True, related_name='children')
    name = models.CharField(max_length=100)
    order = models.PositiveIntegerField(default=1)
    description = models.TextField(blank=True)

    class Meta:
        ordering = ['order']
        unique_together = ('subject', 'name', 'parent')

    def __str__(self):
        full_path = [self.name]
        p = self.parent
        while p:
            full_path.append(p.name)
            p = p.parent
        return " > ".join(reversed(full_path))

class Keyword(BaseModel):
    name = models.CharField(max_length=50, unique=True)
    
    def __str__(self):
        return self.name

class Term(BaseModel):
    # 기존 Term 모델 유지 (하위 호환)
    word = models.CharField(max_length=100, unique=True, help_text="용어명")
    definition = models.TextField(help_text="용어 설명")

    def __str__(self):
        return self.word

class QuestionTerm(BaseModel):
    # 기존 QuestionTerm 모델 유지
    question = models.ForeignKey('questions.Question', on_delete=models.CASCADE, related_name='question_terms')
    term = models.ForeignKey(Term, on_delete=models.CASCADE, related_name='term_questions')

    class Meta:
        unique_together = ('question', 'term')

    def __str__(self):
        return f"{self.question} - {self.term}"
