from django.views.generic import TemplateView
from django.db.models import Count
from rest_framework import viewsets
from .models import Question, UserAttempt
from knowledge.models import Topic
from exams.models import Subject
from .serializers import QuestionSerializer

class HomeView(TemplateView):
    template_name = 'questions/index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # 1. 기본 통계
        context['total_questions'] = Question.objects.count()
        context['total_topics'] = Topic.objects.count()
        
        # 2. 과목/단원별 통계 (빈출 통계 초안)
        context['topic_stats'] = Topic.objects.annotate(
            q_count=Count('questions')
        ).filter(q_count__gt=0).order_by('-q_count')
        
        # 3. 나의 학습 현황 (로그인 시)
        if self.request.user.is_authenticated:
            attempts = UserAttempt.objects.filter(user=self.request.user)
            total = attempts.count()
            if total > 0:
                correct = attempts.filter(is_correct=True).count()
                context['success_rate'] = round((correct / total) * 100, 1)
            context['recent_attempts'] = attempts.select_related('question').order_by('-created_at')[:5]

        # 4. 오늘의 추천 문제 (랜덤 하나)
        context['random_question'] = Question.objects.order_by('?').first()
        
        return context

class QuestionViewSet(viewsets.ReadOnlyModelViewSet):
    """
    기출문제 조회를 위한 API 엔드포인트
    """
    queryset = Question.objects.all().select_related('subject__exam', 'explanation').prefetch_related('choices', 'topics', 'keywords')
    serializer_class = QuestionSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        exam_id = self.request.query_params.get('exam')
        subject_id = self.request.query_params.get('subject')
        topic_id = self.request.query_params.get('topic')

        if exam_id:
            queryset = queryset.filter(subject__exam_id=exam_id)
        if subject_id:
            queryset = queryset.filter(subject_id=subject_id)
        if topic_id:
            queryset = queryset.filter(topics__id=topic_id)
            
        return queryset
