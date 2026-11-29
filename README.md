# ClassSaathi

A multilingual, voice-first AI teaching assistant for independent tutors and small tuition centres.

## Overview

ClassSaathi helps tutors prepare lessons, conduct assessments, understand individual student weaknesses, and personalize learning through persistent student intelligence and agentic workflows.

**Hackathon:** Scaler × Wispr Flow — India Runs on Voice
**Domain:** Education
**Primary Users:** Independent tutors and small tuition centres
**Initial Languages:** Hindi, English, Hinglish
**Demo Scope:** Class 8 Mathematics, Science, and English

## Features

- **Voice-powered lesson planner** - Dictate lesson requests in natural language
- **Voice-based oral assessment** - Students answer in Hindi, English, or Hinglish
- **Persistent student learning profiles** - Track mastery, misconceptions, and progress
- **Adaptive practice generator** - Generate targeted practice based on weaknesses
- **Tutor dashboard** - View student progress, scores, and recommendations

## Tech Stack

- **Frontend:** React + Vite
- **Backend:** FastAPI
- **Agent Orchestration:** LangGraph
- **LLM:** Gemini / Groq-compatible
- **Database:** PostgreSQL + pgvector
- **Voice Input:** Wispr Flow (desktop dictation)
- **Voice Output:** Browser TTS

## Quick Start

### Prerequisites

- Docker and Docker Compose
- Python 3.12+ (for local development)

### Using Docker (Recommended)

```bash
# Clone the repository
git clone <your-repo-url>
cd classsaathi

# Start the application
docker-compose up --build
```

The API will be available at:
- **API:** http://localhost:8000
- **Interactive Docs:** http://localhost:8000/docs
- **Health Check:** http://localhost:8000/health

Start the frontend in a separate terminal:

```bash
cd frontend
npm install
npm run dev
```

The frontend will be available at the local URL printed by Vite.

### Local Development

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up environment
cp .env.example .env
# Edit .env with your settings

# Start PostgreSQL (using Docker)
docker-compose up -d db

# Run database initialization and seeds
python -m scripts.seed_subjects
python -m scripts.seed_students

# Start the application
uvicorn app.main:app --reload
```

## Project Structure

```
classsaathi/
├── app/
│   ├── api/           # API routes
│   ├── core/          # Configuration
│   ├── db/            # Database session and base
│   ├── models/        # SQLAlchemy models
│   ├── schemas/       # Pydantic schemas
│   ├── services/      # Business logic
│   └── main.py        # FastAPI application
├── frontend/          # React tutor-facing landing page
├── scripts/           # Seed scripts
├── migrations/        # Alembic migrations
├── tests/             # Test files
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
└── .env.example
```

## API Endpoints

### Students

| Method | Endpoint | Description | Success | Errors |
|--------|----------|-------------|---------|--------|
| POST | `/api/v1/students` | Create a student | `201 StudentResponse` | `404` tutor not found, `422` invalid body |
| GET | `/api/v1/students?page=1&page_size=20` | List tutor students | `200 {students, total, page, page_size}` | `422` invalid pagination |
| GET | `/api/v1/students/{student_id}` | Get a student | `200 StudentResponse` | `404` not found |
| PATCH | `/api/v1/students/{student_id}` | Update a student | `200 StudentResponse` | `404` not found, `422` invalid body |
| DELETE | `/api/v1/students/{student_id}` | Delete a student | `204` | `404` not found |

### Subjects and topics

| Method | Endpoint | Description | Success | Errors |
|--------|----------|-------------|---------|--------|
| GET | `/api/v1/subjects?page=1&page_size=20` | List shared subjects | `200 {subjects, total, page, page_size}` | `422` invalid pagination |
| GET | `/api/v1/subjects/{subject_id}` | Get a subject | `200 SubjectResponse` | `404` not found |
| GET | `/api/v1/subjects/{subject_id}/topics?page=1&page_size=20` | List subject topics | `200 {topics, total, page, page_size}` | `404` subject not found, `422` invalid pagination |
| GET | `/api/v1/topics/{topic_id}` | Get a topic | `200 TopicResponse` | `404` not found |

Subject and topic catalog records are shared and read-only through these routes.

### Lessons

| Method | Endpoint | Description | Success | Errors |
|--------|----------|-------------|---------|--------|
| POST | `/api/v1/lessons` | Create a tutor lesson | `201 LessonResponse` | `404` tutor/subject not found, `422` invalid body |
| GET | `/api/v1/lessons?page=1&page_size=20` | List tutor lessons (optional `subject_id`, `status`) | `200 {lessons, total, page, page_size}` | `422` invalid filters |
| GET | `/api/v1/lessons/{lesson_id}` | Get a tutor lesson | `200 LessonResponse` | `404` not found |
| PATCH | `/api/v1/lessons/{lesson_id}` | Update a tutor lesson | `200 LessonResponse` | `404` not found, `422` invalid body |
| DELETE | `/api/v1/lessons/{lesson_id}` | Delete a tutor lesson | `204` | `404` not found |

Lesson creation request:

```json
{
  "subject_id": "subject-uuid",
  "grade": "8",
  "title": "Linear equations",
  "content": "Lesson plan content",
  "duration_minutes": 40,
  "language": "en",
  "difficulty": "mixed",
  "status": "draft"
}
```

### Learning materials and knowledge search

| Method | Endpoint | Description | Success | Errors |
|--------|----------|-------------|---------|--------|
| POST | `/api/v1/materials` | Add shared learning material | `201 MaterialResponse` | `404` subject/topic not found, `422` invalid body |
| GET | `/api/v1/materials?page=1&page_size=20` | List shared materials (optional `subject_id`, `topic_id`, `language`) | `200 {materials, total, page, page_size}` | `422` invalid filters |
| GET | `/api/v1/materials/{material_id}` | Get a material | `200 MaterialResponse` | `404` not found |
| DELETE | `/api/v1/materials/{material_id}` | Delete a material | `204` | `404` not found |
| POST | `/api/v1/knowledge/search` | Search the knowledge base | Not implemented | `501` retrieval service unavailable, `422` invalid body |

Materials are shared catalog content because the current model has no tutor owner. Material creation request:

```json
{
  "subject_id": "subject-uuid",
  "topic_id": "topic-uuid",
  "content": "Educational content",
  "language": "en",
  "source": "Textbook",
  "material_metadata": {}
}
```

Lesson creation returns `LessonResponse` with `id`, `tutor_id`, `subject_id`, `grade`, `title`, `content`, `duration_minutes`, `language`, `difficulty`, `status`, `created_at`, and `updated_at`. Lesson PATCH accepts one or more of those editable lesson fields, excluding `id`, `tutor_id`, and timestamps.

Material creation returns `MaterialResponse` with `id`, `subject_id`, `topic_id`, `content`, `language`, `source`, `material_metadata`, `created_at`, and `updated_at`. Vector embeddings are never included in API responses. List response objects use the keys shown above and include `total`, `page`, and `page_size`. The API uses the fixed demo tutor ID until authentication is implemented.

## Demo Data

The seed scripts create:
- **1 Demo Tutor:** Priya Sharma (hinglish)
- **10 Demo Students:** Mix of Hindi, English, and Hinglish preferences
- **3 Subjects:** Mathematics, Science, English
- **50+ Topics:** Class 8 curriculum topics per subject

## Development Roadmap

| Milestone | Focus | Status |
|-----------|-------|--------|
| M1 | Database, migrations, seed data, student CRUD | ✅ Done |
| M2 | Educational knowledge base and RAG | 🔄 Next |
| M3 | Lesson and quiz generation | ⏳ |
| M4 | Assessment engine and answer evaluation | ⏳ |
| M5 | Student mastery and personalization | ⏳ |
| M6 | LangGraph orchestration and tool calling | ⏳ |
| M7 | React dashboard, multilingual input, voice output | ⏳ |
| M8 | Evaluation, demo rehearsal, submission | ⏳ |

## Testing

```bash
# Run tests
pytest

# Run with coverage
pytest --cov=app --cov-report=html
```

## Environment Variables

See `.env.example` for all available configuration options.

Key variables:
- `DATABASE_URL` - PostgreSQL connection string
- `APP_ENV` - Environment (development/production)
- `DEBUG` - Enable debug mode
- `GEMINI_API_KEY` - Optional LLM API key
- `GROQ_API_KEY` - Optional LLM API key

## License

MIT License - Built for Scaler × Wispr Flow Hackathon