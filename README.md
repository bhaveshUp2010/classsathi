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

## API Endpoints (M1 - Student Management)

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/v1/students` | Create a new student |
| GET | `/api/v1/students` | List all students (paginated) |
| GET | `/api/v1/students/{id}` | Get a student by ID |
| PATCH | `/api/v1/students/{id}` | Update a student |
| DELETE | `/api/v1/students/{id}` | Delete a student |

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