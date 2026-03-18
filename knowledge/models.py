from django.db import models
from core.models import BaseModel
from questions.models import Question

class Term(BaseModel):
    word = models.CharField(max_length=100, unique=True, help_text="용어명")
    definition = models.TextField(help_text="용어 설명")

    def __str__(self):
        return self.word

class QuestionTerm(BaseModel):
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='question_terms')
    term = models.ForeignKey(Term, on_delete=models.CASCADE, related_name='term_questions')

    class Meta:
        unique_together = ('question', 'term')

    def __str__(self):
        return f"{self.question} - {self.term}"
