from rest_framework import serializers
from .models import Question, Choice, Explanation

class ChoiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Choice
        fields = ['number', 'content']

class ExplanationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Explanation
        fields = ['full_text', 'choice_explanations']

class QuestionSerializer(serializers.ModelSerializer):
    choices = ChoiceSerializer(many=True, read_only=True)
    explanation = ExplanationSerializer(read_only=True)
    subject_name = serializers.CharField(source='subject.name', read_only=True)
    exam_name = serializers.CharField(source='subject.exam.name', read_only=True)

    class Meta:
        model = Question
        fields = [
            'id', 'exam_name', 'subject_name', 'number', 'text', 
            'choices', 'answer', 'explanation'
        ]
