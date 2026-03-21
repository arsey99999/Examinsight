import os
import django
import hashlib

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from exams.models import Exam, Subject
from questions.models import Question, Choice, Explanation, QuestionTopic, QuestionKeyword
from knowledge.models import Topic, Keyword, Term

def seed():
    # 1. Exam 생성
    exam, _ = Exam.objects.get_or_create(
        name="경찰공무원 순경공채",
        year=2024,
        round=1
    )
    print(f"Created Exam: {exam}")

    # 2. Subject 생성
    subject, _ = Subject.objects.get_or_create(
        exam=exam,
        name="형사법",
        order=1
    )
    print(f"Created Subject: {subject}")

    # 3. Topic (단원) 트리 생성
    parent_topic, _ = Topic.objects.get_or_create(
        subject=subject,
        name="형법총론",
        order=1
    )
    child_topic, _ = Topic.objects.get_or_create(
        subject=subject,
        name="죄형법정주의",
        parent=parent_topic,
        order=1
    )
    print(f"Created Topics: {parent_topic} > {child_topic}")

    # 4. Keyword 생성
    kw1, _ = Keyword.objects.get_or_create(name="명확성의 원칙")
    kw2, _ = Keyword.objects.get_or_create(name="관습형법 금지")
    print(f"Created Keywords: {kw1}, {kw2}")

    # 5. Question 생성 (해시 자동 생성됨)
    question_text = "다음 중 죄형법정주의의 파생원칙에 대한 설명으로 가장 적절하지 않은 것은?"
    question, created = Question.objects.get_or_create(
        subject=subject,
        number=1,
        text=question_text,
        answer=3,
        difficulty=3
    )
    if created:
        print(f"Created Question: {question}")

        # 6. Choices 생성
        choices = [
            (1, "관습형법금지의 원칙은 성문의 법률에 의해서만 처벌할 수 있다는 원칙이다."),
            (2, "명확성의 원칙은 법문의 내용이 일반인이 알 수 있도록 구체적이어야 한다는 원칙이다."),
            (3, "소급효금지의 원칙은 행위 당시의 법이 아닌 사후에 제정된 법으로 처벌할 수 있다는 원칙이다."),
            (4, "유추해석금지의 원칙은 법문의 가능한 의미를 넘어서는 해석을 금지한다."),
        ]
        for num, content in choices:
            Choice.objects.get_or_create(question=question, number=num, content=content)

        # 7. Explanation 생성
        Explanation.objects.get_or_create(
            question=question,
            full_text="소급효금지의 원칙은 행위 시의 법률에 의하여 처벌하여야 하며, 행위 후 제정된 법률로 처벌할 수 없다는 원칙입니다.",
            choice_explanations={
                "3": "오답입니다. 사후에 제정된 법으로 처벌할 수 '없는' 것이 원칙입니다."
            }
        )

        # 8. Topic/Keyword 연결
        QuestionTopic.objects.get_or_create(question=question, topic=child_topic)
        QuestionKeyword.objects.get_or_create(question=question, keyword=kw1)
        QuestionKeyword.objects.get_or_create(question=question, keyword=kw2)
        print("Linked Question with Topics and Keywords")

if __name__ == '__main__':
    seed()
