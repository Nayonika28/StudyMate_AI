"""View modules for StudyMate AI."""

from views.answer_improver import render_answer_improver
from views.concept_explainer import render_concept_explainer
from views.dashboard import render_dashboard
from views.notes_summarizer import render_notes_summarizer
from views.quiz_generator import render_quiz_generator

__all__ = [
    "render_answer_improver",
    "render_concept_explainer",
    "render_dashboard",
    "render_notes_summarizer",
    "render_quiz_generator",
]
