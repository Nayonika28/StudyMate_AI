# StudyMate AI

A premium, modern AI-powered student productivity platform built with **Python**, **Streamlit**, and the **Google Gemini API** (`google-genai`). StudyMate AI bundles four focused study tools — summarization, quiz generation, answer refinement, and concept explanation — into a single elegant workspace with a custom "Sage Emerald" design system.

## Features

- **Dashboard** — Welcome overview, live Gemini connection status with a built-in connection tester, metric cards, and quick-launch workspace cards.
- **Notes Summarizer** — Paste lecture notes or upload study documents (**PDF, DOCX, TXT** — processed in memory, never stored). Choose summary format (bullet points, Cornell notes, executive paragraph, key terms), detail depth, and an optional focus topic. Large documents are automatically chunked and synthesized.
- **Quiz Generator** — Turn any topic or notes into practice quizzes with configurable format (multiple choice, short answer, true/false, mixed), difficulty, and question count.
- **Answer Improver** — Refine draft answers with optional assignment-prompt context, improvement goals, and academic-level targeting.
- **Concept Explainer** — Break down tricky concepts with adjustable depth (ELI5 → technical deep dive), optional subject context, real-world analogies, and worked examples.

All four tools share a consistent two-panel workspace (inputs → generated output), validation, reset controls, and styled success/error states.

## Technology Stack

| Layer | Technology |
|---|---|
| Frontend | Streamlit 1.38+ (custom CSS design system) |
| AI | Google Gemini via `google-genai` SDK |
| Documents | `pypdf` (PDF), `python-docx` (DOCX), UTF-8 TXT |
| Config | `python-dotenv` for `.env` secrets |
| HTTP | `httpx` / `httpx2` / `requests` (Gemini SDK transport & error handling) |

## Installation

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate   |   macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

## Environment Setup

1. Create a free API key at [Google AI Studio](https://aistudio.google.com/).
2. Create a `.env` file in the project root:

   ```env
   GEMINI_API_KEY=your_api_key_here
   ```

   Optionally override the model (default: `gemini-3.5-flash-lite`):

   ```env
   GEMINI_MODEL=gemini-3.5-flash-lite
   ```

3. `.env` is listed in `.gitignore` — never commit your key.

## Run the Application

```bash
streamlit run app.py
```

Then open http://localhost:8501. The dashboard shows live connection status; use **Test Gemini Connection** to verify your key.

## Document Uploads

- Supported formats: **PDF, DOCX, TXT** (max 10 MB).
- Files are read into memory and discarded — nothing is written to disk.
- Scanned/image-only PDFs are detected and reported (no OCR).
- Password-protected, corrupted, empty, oversized, and unsupported files are rejected with clear messages.
- If both a document and pasted notes are present, choose the source with the **Summarize from** toggle.

## Project Structure

```
app.py                  # Streamlit entry point & page router
components/             # Reusable UI: sidebar, header, cards, workspace shell
config/settings.py      # App metadata, navigation, feature registry
services/
  ai_service.py         # Gemini client, prompt builders, error handling
  document_service.py   # In-memory PDF/DOCX/TXT extraction & validation
styles/theme.py         # Sage Emerald design system (CSS)
views/                  # Dashboard + four feature workspaces
.streamlit/config.toml  # Streamlit-native theme colors
```

## Error Handling

The AI layer maps API failures to friendly messages: invalid/expired keys, quota & rate limits, missing models, server errors, and network failures — without ever exposing the API key.
