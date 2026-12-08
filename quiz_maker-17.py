# === Stage 17: Статусы записей ===
# Project: QuizMaker
from enum import Enum


class QuestionStatus(Enum):
    DRAFT = "draft"
    UNDER_REVIEW = "under_review"
    APPROVED = "approved"
    ACTIVE = "active"
    ARCHIVED = "archived"
    REJECTED = "rejected"


_TRANSITIONS = {
    QuestionStatus.DRAFT: (QuestionStatus.UNDER_REVIEW, QuestionStatus.REJECTED),
    QuestionStatus.UNDER_REVIEW: (QuestionStatus.APPROVED, QuestionStatus.REJECTED),
    QuestionStatus.APPROVED: (QuestionStatus.ACTIVE, QuestionStatus.ARCHIVED, QuestionStatus.UNDER_REVIEW),
    QuestionStatus.ACTIVE: (QuestionStatus.ARCHIVED, QuestionStatus.UNDER_REVIEW),
    QuestionStatus.ARCHIVED: (QuestionStatus.DRAFT, QuestionStatus.ACTIVE, QuestionStatus.UNDER_REVIEW),
    QuestionStatus.REJECTED: (QuestionStatus.DRAFT),
}


def transition(start, end):
    if start not in _TRANSITIONS:
        raise ValueError(f"unknown start status: {start}")
    if end not in _TRANSITIONS[start]:
        raise ValueError(f"transition from {start} to {end} is not allowed")
    return end
