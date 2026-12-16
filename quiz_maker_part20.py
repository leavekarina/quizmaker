# === Stage 20: Просмотр истории ===
# Project: QuizMaker
"""Модуль просмотра истории записи «вопрос» в компактном виде.

Отображает историю одной записи вопроса:
создатель, тематика, сложность, оценка уровня,
приведение к строке и разбор строки обратно в структуру.
"""

from datetime import datetime

__all__ = ["QuestionHistory", "format_question_history", "parse_question_history"]


class QuestionHistory:
    """Компактное представление истории записи «вопрос»."""

    def __init__(self, question_id, author, topic, difficulty, points, created_at):
        self.question_id = question_id
        self.author = author
        self.topic = topic
        self.difficulty = difficulty
        self.points = points
        self.created_at = created_at

    def difficulty_label(self):
        """Формирует текстовый ярлык сложности."""
        if self.difficulty <= 10:
            return "легкий"
        if self.difficulty <= 30:
            return "средний"
        return "сложный"

    def summary(self):
        """Краткое строковое описание истории вопроса."""
        return (
            f"#{self.question_id} «{self.topic}» "
            f"[{self.difficulty_label()}] "
            f"({self.points} баллов) "
            f"автор: {self.author} "
            f"дата: {self.created_at}"
        )

    def __str__(self):
        return self.summary()


def format_question_history(history):
    """Форматирует объект истории в компактную строку."""
    if history is None:
        return "история отсутствует"
    return history.summary()


def parse_question_history(record):
    """Разбирает строку истории обратно в объект QuestionHistory."""
    if record is None:
        return None

    parts = record.split(" «")
    if len(parts) != 2:
        raise ValueError("некорректная история вопроса")

    header, topic = parts
    topic = topic.rstrip("»")

    meta = header.split()
    question_id = int(meta[0][1:])
    difficulty = int(meta[3][1:])
    points = int(meta[5][1:])
    author = meta[7]
    created_at = meta[9]

    return QuestionHistory(
        question_id=question_id,
        author=author,
        topic=topic,
        difficulty=difficulty,
        points=points,
        created_at=created_at,
    )


if __name__ == "__main__":
    sample = (
        "#42 «История России» [средний] (15 баллов) автор: Иванов И.И. дата: 2024-05-17"
    )
    parsed = parse_question_history(sample)
    print(parsed)
    print(format_question_history(parsed))
