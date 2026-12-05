# === Stage 16: Массовое обновление ===
# Project: QuizMaker
import copy


class Question:
    def __init__(self, text, topic, difficulty, points):
        self.text = text
        self.topic = topic
        self.difficulty = difficulty
        self.points = points

    def clone(self):
        return copy.deepcopy(self)


def build_condition_filter(condition):
    """Формирует функцию-фильтр по слову и/или оператору сравнения."""
    if not isinstance(condition, dict):
        raise ValueError("Условие должно быть словарём")

    field = condition.get("field")
    operator = condition.get("operator", "==")
    value = condition.get("value")

    if field is None:
        raise ValueError("В условии обязателен ключ 'field'")

    def _matches(question):
        actual = getattr(question, field, None)
        if operator == "==":
            return actual == value
        if operator == "!=":
            return actual != value
        if operator == ">":
            return actual > value
        if operator == "<":
            return actual < value
        if operator == ">=":
            return actual >= value
        if operator == "<=":
            return actual <= value
        raise ValueError("Неизвестный оператор сравнения: " + str(operator))

    return _matches


def collect_matching_questions(questions, condition):
    """Отбирает вопросы, соответствующие условию."""
    filter_func = build_condition_filter(condition)
    return [q for q in questions if filter_func(q)]


def preview_changes(questions, condition, new_points=None, new_difficulty=None):
    """Формирует предварительный просмотр изменений для отобранных вопросов."""
    changes = []
    filter_func = build_condition_filter(condition)

    for question in questions:
        if not filter_func(question):
            continue

        change = {
            "text": question.text,
            "topic": question.topic,
        }

        if new_points is not None:
            change["points_change"] = new_points
            change["points_before"] = question.points
            change["points_after"] = new_points

        if new_difficulty is not None:
            change["difficulty_change"] = new_difficulty
            change["difficulty_before"] = question.difficulty
            change["difficulty_after"] = new_difficulty

        changes.append(change)

    return changes


def apply_changes(questions, condition, new_points=None, new_difficulty=None):
    """Применяет изменения к отобранным вопросам, возвращая новые экземпляры."""
    modified = []
    filter_func = build_condition_filter(condition)

    for question in questions:
        if not filter_func(question):
            continue

        clone = question.clone()

        if new_points is not None:
            clone.points = new_points

        if new_difficulty is not None:
            clone.difficulty = new_difficulty

        modified.append(clone)

    return modified
