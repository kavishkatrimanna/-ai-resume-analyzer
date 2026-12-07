# ResumeIQ — AI Resume Analyzer

A full-stack app that extracts structured information from PDF resumes, compares resume skills with a job description, and returns skill gaps and practical recommendations.

> **Technical honesty:** this version uses deterministic, rule-based text processing and keyword matching. It does not call a generative AI model. The match score is a transparent heuristic, not a hiring prediction.

## Features
- PDF upload and extraction with `pypdf` (5 MB limit)
- PDF validation and handling for unreadable/scanned files
- Resume section parsing: summary, education, skills, projects, experience, certifications, languages and interests
- Skill extraction and category grouping
- Structured education, experience and project parsing
- Job-description skill extraction, matched/missing skills and percentage match
- Weighted heuristic score and tailored rule-based recommendations
- React dashboard and FastAPI REST API
- Analysis history stored in PostgreSQL (Docker) or SQLite (local)
- Pytest unit tests

## Architecture
React + Vite → FastAPI → pypdf/text cleaning/section parser → skill extraction + resume parsing → matching/scoring → SQLAlchemy → PostgreSQL or SQLite.

## Local setup

### Backend
```bash
cd backend
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
API: `http://localhost:8000`; Swagger docs: `http://localhost:8000/docs`. Local database defaults to SQLite.

### Frontend (new terminal)
```bash
cd frontend
npm install
npm run dev
```
Open `http://localhost:5173`. If the API is hosted elsewhere, set `VITE_API_BASE_URL` in `frontend/.env`.

## Docker
From the root:
```bash
cp .env.example .env
# Change POSTGRES_PASSWORD in .env before using beyond local testing.
docker compose up --build
```
Open `http://localhost:8080`. API docs: `http://localhost:8000/docs`.

## Tests
```bash
cd backend
source .venv/bin/activate
pytest -q
```

## API
- `GET /api/health` — service health
- `POST /api/analyze` — multipart `file` (PDF) and `job_description`
- `GET /api/history?limit=10` — recent analysis metadata
- `GET /api/history/{analysis_id}` — retrieve a saved analysis

## Scoring
- Skills: 60% — proportion of detected job-description skills also found in the resume
- Experience: 20% — coarse count-based signal
- Education: 10% — basic presence signal
- Projects: 10% — coarse count-based signal

This is an educational prototype. Keyword extraction cannot reliably infer context, proficiency or equivalence. The experience/project parsers support common layouts and may need adjustment for unusual resumes. Users should verify every extracted field.

## Privacy and limitations
- Original PDF bytes are not stored.
- The database stores the filename and extracted analysis result, including resume section text that may contain personal information.
- Scanned/image-only PDFs are not OCR-processed.
- No authentication or per-user access controls are included. Do not deploy with real personal data until access control, retention/deletion controls and security hardening are implemented.
- Use synthetic resume data in portfolio demonstrations.

## Next improvements
OCR; richer skills taxonomy and synonym handling; layout-aware parsing; authentication and per-user data isolation; deletion/retention controls; integration tests; deployment monitoring; optional consent-based LLM explanations.

## Stack
Python · FastAPI · pypdf · SQLAlchemy · PostgreSQL · React · Vite · Docker · pytest
