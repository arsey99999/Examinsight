from django.db import models
from core.models import BaseModel

class Exam(BaseModel):
    name = models.CharField(max_length=100, help_text="시험 명칭 (예: 정보처리기사)")
    year = models.IntegerField(help_text="시행 연도")
    round = models.IntegerField(help_text="회차")

    class Meta:
        ordering = ['-year', '-round']

    def __str__(self):
        return f"{self.year}년 제{self.round}회 {self.name}"

class Subject(BaseModel):
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE, related_name='subjects')
    name = models.CharField(max_length=100)
    order = models.PositiveIntegerField(default=1, help_text="과목 순서")

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"[{self.exam.name}] {self.name}"
