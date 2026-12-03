# === Stage 15: Слияние записей ===
# Project: QuizMaker
def merge_questions(question_a, question_b, field_selector):
    merged_fields = {
        "text": field_selector(question_a, question_b, "text"),
        "topic": field_selector(question_a, question_b, "topic"),
        "difficulty": field_selector(question_a, question_b, "difficulty"),
        "points": field_selector(question_a, question_b, "points"),
    }
    merged = dict(merged_fields)
    merged["options"] = list(question_a.get("options", [])) + list(question_b.get("options", []))
    merged["id"] = question_a.get("id", "None") + "_" + question_b.get("id", "None")
    return merged


def merge_by_value(question_a, question_b, field):
    if question_a.get(field) == question_b.get(field):
        return question_a
    return question_b


def merge_by_priority(question_a, question_a_priority, question_b, question_b_priority):
    if question_a_priority >= question_b_priority:
        return question_a
    return question_b


def merge_by_points(question_a, question_b):
    if question_a.get("points", 0) >= question_b.get("points", 0):
        return question_a
    return question_b


def merge_by_topic(question_a, question_b):
    return merge_by_value(question_a, question_b, "topic")


def merge_by_difficulty(question_a, question_b):
    return merge_by_value(question_a, question_b, "difficulty")


def merge_by_text(question_a, question_b):
    return merge_by_value(question_a, question_b, "text")


def merge_by_priority_and_points(question_a, question_a_priority, question_b, question_b_priority):
    base = merge_by_priority(question_a, question_a_priority, question_b, question_b_priority)
    return base


def merge_rounds(round_a, round_b, field_selector):
    merged_fields = {
        "text": field_selector(round_a, round_b, "text"),
        "topic": field_selector(round_a, round_b, "topic"),
        "difficulty": field_selector(round_a, round_b, "difficulty"),
        "points": field_selector(round_a, round_b, "points"),
    }
    merged = dict(merged_fields)
    merged["options"] = list(round_a.get("options", [])) + list(round_b.get("options", []))
    merged["id"] = round_a.get("id", "None") + "_" + round_b.get("id", "None")
    return merged
