# === Stage 21: Общая сводка ===
# Project: QuizMaker
def summarize_quiz(questions):
    """Сводка по всем вопросам: количество, распределение по темам и свежие записи."""
    if not questions:
        return {
            "total": 0,
            "topics": {},
            "difficulty": {},
            "recent": [],
        }

    topics = {}
    difficulty = {}
    recent = []

    for question in questions:
        topic = question.get("topic")
        difficulty = question.get("difficulty")

        if topic is not None:
            topics[topic] = topics.get(topic, 0) + 1

        if difficulty is not None:
            difficulty[difficulty] = difficulty.get(difficulty, 0) + 1

        recent.append(question)

    recent.sort(key=lambda q: q.get("created_at", 0), reverse=True)
    recent = recent[:5]

    return {
        "total": len(questions),
        "topics": topics,
        "difficulty": difficulty,
        "recent": recent,
    }
