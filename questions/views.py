from django.views.generic import TemplateView
from rest_framework import viewsets
from .models import Question, Choice, Explanation
from exams.models import Exam, Subject
from knowledge.models import Term
from .serializers import QuestionSerializer

class HomeView(TemplateView):
    template_name = 'questions/index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # 프로토타입용 샘플 데이터 (첫 번째 문제)
        question = Question.objects.first()
        if question:
            context['question'] = question
            context['choices'] = question.choices.all()
            context['explanation'] = getattr(question, 'explanation', None)
            context['terms'] = Term.objects.all() # 일단 모든 용어를 넘김
        return context

class QuestionViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Question.objects.all().select_related('subject__exam', 'explanation').prefetch_related('choices')
    serializer_class = QuestionSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        exam_id = self.request.query_params.get('exam')
        subject_id = self.request.query_params.get('subject')

        if exam_id:
            queryset = queryset.filter(subject__exam_id=exam_id)
        if subject_id:
            queryset = queryset.filter(subject_id=subject_id)
            
        return queryset
