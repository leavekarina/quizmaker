# === Stage 18: Смена статуса ===
# Project: QuizMaker
import enum


class QuestionStatus(enum.Enum):
    DRAFT = "draft"
    READY = "ready"
    ACTIVE = "active"
    ARCHIVED = "archived"
    RETIRED = "retired"


class StatusTransitionError(Exception):
    def __init__(self, from_status, to_status, reason):
        self.from_status = from_status
        self.to_status = to_status
        self.reason = reason
        super().__init__(self._format_message())

    def _format_message(self):
        return (
            f"Недопустимый переход статуса: {self.from_status.value} -> {self.to_status.value}. "
            f"Причина: {self.reason}"
        )


class Question:
    def __init__(self, text, topic, difficulty, points):
        self.text = text
        self.topic = topic
        self.difficulty = difficulty
        self.points = points
        self.status = QuestionStatus.DRAFT

    def set_status(self, new_status, reason=None):
        if not isinstance(new_status, QuestionStatus):
            raise StatusTransitionError(
                self.status, new_status, "Статус не является QuestionStatus"
            )

        valid_transitions = self._get_valid_transitions()
        if new_status not in valid_transitions:
            raise StatusTransitionError(
                self.status, new_status, reason or "Переход не разрешён"
            )

        self.status = new_status
        if reason:
            self.status_history.append((new_status, reason))

    def _get_valid_transitions(self):
        current = self.status
        if current == QuestionStatus.DRAFT:
            return {QuestionStatus.READY, QuestionStatus.ARCHIVED}
        if current == QuestionStatus.READY:
            return {QuestionStatus.ACTIVE, QuestionStatus.DRAFT, QuestionStatus.ARCHIVED}
        if current == QuestionStatus.ACTIVE:
            return {QuestionStatus.READY, QuestionStatus.ARCHIVED}
        if current == QuestionStatus.ARCHIVED:
            return {QuestionStatus.DRAFT, QuestionStatus.RETIRED}
        if current == QuestionStatus.RETIRED:
            return set()
        return set()

    def __repr__(self):
        return (
            f"Question(text={self.text!r}, topic={self.topic!r}, "
            f"difficulty={self.difficulty!r}, points={self.points}, "
            f"status={self.status.value})"
        )


if __name__ == "__main__":
    sample = Question("Сколько планет в Солнечной системе?", "астрономия", "easy", 10)
    print(sample)
    sample.set_status(QuestionStatus.READY, reason="Проверено модератором")
    print(sample)
    try:
        sample.set_status(QuestionStatus.ACTIVE, reason="Попытка без проверки")
    except StatusTransitionError as e:
        print(f"Ошибка: {e}")
        print(f"Причина: {e.reason}")
        print(f"История: {sample.status_history}")
