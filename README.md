# 🎯 ExamInsight (기출인사이트)
> **"단순히 문제를 모으는 것을 넘어, 기출을 완벽하게 해부하고 지능적으로 연결합니다."**

ExamInsight은 경찰 기출을 시작으로 모든 공무원 직종으로 확장 가능한 **지능형 기출문제 학습 플랫폼**입니다. 어려운 법률 용어와 딱딱한 해설의 벽을 낮추고, 데이터 구조화와 RAG(검색 증강 생성) 기술을 통해 수험생에게 최적화된 학습 경험을 제공합니다.

## 🌟 핵심 서비스 비전

1. **기출 데이터의 구조화 (Atomic Data)**
   - 문제를 단순 텍스트가 아닌 선지별 해설, 출제 포인트, 관련 판례 등 데이터 단위로 쪼개어 관리합니다.
2. **컨텍스트 기반 학습 (Contextual Learning)**
   - 문제 풀이 중 모르는 단어(용어)를 즉시 확인하는 **마우스오버/토글 해설** 기능을 제공합니다.
3. **지능형 해설 (AI-Powered RAG)**
   - 법 조문, 판례, 개념 요약 데이터를 바탕으로 수험생의 눈높이에 맞는 맞춤형 AI 해설을 생성합니다.

## 🛠 기술 스택

- **Backend**: Python 3.12, Django 6.0 (DRF)
- **Database**: Supabase (PostgreSQL) + pgvector (향후 확장)
- **Environment**: django-environ (보안 및 설정 관리)
- **AI Strategy**: RAG (Retrieval-Augmented Generation) 기반 맞춤형 학습 보조

## 📁 앱 구성 및 역할

- `core/`: 공통 기반 모델 (`BaseModel`) 및 유틸리티
- `exams/`: 시험 정보(`Exam`) 및 과목(`Subject`) 관리
- `questions/`: 문제, 객관식 선지, 정답, 상세 해설 관리 및 API 제공
- `knowledge/`: 전문 용어(`Term`) 사전 및 문제와의 연결(`QuestionTerm`) 관리

## 🚀 로드맵 (Roadmap)

### Phase 1: MVP - 기초 구축 (현재 단계) ✅
- Django 프로젝트 초기화 및 앱 분리 구조 설계
- 기출문제 분석을 위한 관계형 DB 스키마 구축
- 초기 데이터 시딩 및 기본 조회 API 개발

### Phase 2: UX & Content - 학습 경험 강화 🔄
- 경찰 기출 데이터 대량 마이그레이션
- 프론트엔드 연동: 해설 토글 및 용어 툴팁 UI 구현
- 사용자 오답노트 및 북마크 기능 추가

### Phase 3: AI & RAG - 지능화 단계 🔜
- 판례 및 조문 데이터 벡터화 (Vector Embeddings)
- RAG 기반 "쉬운 해설" 및 "암기 포인트" 생성 기능
- 유사 논점 문제 자동 추천 시스템

## ⚙️ 시작하기 (Quick Start)

1. **의존성 설치**
   ```bash
   pip install -r requirements.txt
   ```

2. **환경 변수 설정 (`.env`)**
   ```env
   DEBUG=True
   SECRET_KEY=your-secret-key
   DATABASE_URL=postgres://user:password@db-host:5432/dbname  # 또는 sqlite:///db.sqlite3
   ```

3. **DB 초기화 및 실행**
   ```bash
   python manage.py migrate
   python seed_data.py
   python manage.py runserver
   ```

## 🔗 API 명세 (Draft)
- `GET /api/questions/`: 기출문제 목록 (exam, subject 필터 지원)
- `GET /api/questions/{id}/`: 문제 상세, 선지, 해설, 연관 용어 포함
