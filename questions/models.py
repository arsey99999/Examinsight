from django.db import models
from django.conf import settings
from core.models import BaseModel
from exams.models import Subject
from knowledge.models import Topic, Keyword
import hashlib

class Question(BaseModel):
    DIFFICULTY_CHOICES = [(i, f'Level {i}') for i in range(1, 6)]

    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='questions')
    number = models.IntegerField(help_text="문제 번호")
    text = models.TextField(help_text="문제 지문")
    answer = models.IntegerField(help_text="정답 번호 (1-4)")
    
    # 신규 필드 (메타데이터 및 중복 방지)
    difficulty = models.IntegerField(choices=DIFFICULTY_CHOICES, default=3)
    search_text = models.TextField(blank=True, help_text="검색 최적화용 텍스트")
    question_hash = models.CharField(max_length=64, unique=True, editable=False, null=True, blank=True)
    
    # 다대다 관계
    topics = models.ManyToManyField(Topic, through='QuestionTopic', related_name='questions')
    keywords = models.ManyToManyField(Keyword, through='QuestionKeyword', related_name='questions')

    class Meta:
        ordering = ['number']

    def save(self, *args, **kwargs):
        # 지문 기반 해시 생성 (중복 방지)
        if not self.question_hash:
            text_to_hash = self.text.strip()
            self.question_hash = hashlib.sha256(text_to_hash.encode()).hexdigest()
        
        # 검색용 텍스트 자동 생성 (본문 위주)
        if not self.search_text:
            self.search_text = self.text
            
        super().save(*args, **kwargs)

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

class QuestionTopic(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE)
    is_primary = models.BooleanField(default=True, help_text="주요 단원 여부")

    class Meta:
        unique_together = ('question', 'topic')

class QuestionKeyword(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    keyword = models.ForeignKey(Keyword, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('question', 'keyword')

class UserAttempt(BaseModel):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='attempts')
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='user_attempts')
    selected_answer = models.IntegerField()
    is_correct = models.BooleanField()
    time_taken = models.PositiveIntegerField(help_text="소요 시간(초)", default=0)

    def save(self, *args, **kwargs):
        self.is_correct = (self.selected_answer == self.question.answer)
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"Attempt: {self.user.username} - Q{self.question.number} ({'O' if self.is_correct else 'X'})"
