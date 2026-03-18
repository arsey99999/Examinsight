import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from exams.models import Exam, Subject
from questions.models import Question, Choice, Explanation
from knowledge.models import Term, QuestionTerm

def seed():
    # 1. Exam 생성
    exam, _ = Exam.objects.get_or_create(
        name="정보처리기사",
        year=2024,
        round=1
    )
    print(f"Created Exam: {exam}")

    # 2. Subject 생성
    subject, _ = Subject.objects.get_or_create(
        exam=exam,
        name="소프트웨어 설계",
        order=1
    )
    print(f"Created Subject: {subject}")

    # 3. Question 생성
    question, _ = Question.objects.get_or_create(
        subject=subject,
        number=1,
        text="객체지향 분석 방법론 중 E-R 다이어그램을 사용하여 개체들의 관계를 그래픽하게 표현하는 방법은?",
        answer=1
    )
    print(f"Created Question: {question}")

    # 4. Choices 생성
    choices = [
        (1, "Coad-Yourdon 방법"),
        (2, "Booch 방법"),
        (3, "Jacobson 방법"),
        (4, "Wirfs-Brock 방법"),
    ]
    for num, content in choices:
        Choice.objects.get_or_create(
            question=question,
            number=num,
            content=content
        )
    print("Created Choices")

    # 5. Explanation 생성
    Explanation.objects.get_or_create(
        question=question,
        full_text="Coad-Yourdon 방법은 E-R 다이어그램을 사용하여 개체들의 관계를 표현하는 객체지향 분석 방법론입니다.",
        choice_explanations={
            "1": "정답입니다. Coad-Yourdon은 E-R 다이어그램을 활용합니다.",
            "2": "Booch 방법은 미시적 및 거시적 개발 프로세스를 모두 사용하는 분석 방법입니다.",
            "3": "Jacobson 방법은 Use-case를 강조합니다.",
            "4": "Wirfs-Brock 방법은 분석보다는 설계 중심입니다."
        }
    )
    print("Created Explanation")

    # 6. Term 생성 및 연결
    term, _ = Term.objects.get_or_create(
        word="E-R 다이어그램",
        definition="Entity-Relationship Diagram. 개체와 개체 간의 관계를 도표로 나타낸 것."
    )
    QuestionTerm.objects.get_or_create(question=question, term=term)
    print(f"Created Term and Link: {term}")

if __name__ == '__main__':
    seed()
