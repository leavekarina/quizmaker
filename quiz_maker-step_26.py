# === Stage 26: Серии по дням ===
# Project: QuizMaker
def calculate_streaks(quiz_data):
    """Расчёт серий подряд идущих дней с действиями над вопросом.

    Возвращает список серий, где каждая серия — это список дней подряд,
    когда выполнялись действия над вопросом.
    """
    actions = sorted(quiz_data.get("actions", []), key=lambda x: x["day"])
    days = [action["day"] for action in actions]
    streaks = []
    current_streak = []

    for day in days:
        if not current_streak:
            current_streak.append(day)
        elif current_streak and day - current_streak[-1] == 1:
            current_streak.append(day)
        else:
            streaks.append(current_streak)
            current_streak = [day]

    if current_streak:
        streaks.append(current_streak)

    return streaks


def longest_streak(quiz_data):
    """Возвращает длину самой длинной серии действий."""
    streaks = calculate_streaks(quiz_data)
    if not streaks:
        return 0
    return max(len(streak) for streak in streaks)


def get_streak_info(quiz_data):
    """Возвращает информацию о сериях действий над вопросом."""
    streaks = calculate_streaks(quiz_data)
    if not streaks:
        return {"total_days": 0, "streaks": [], "longest_streak": 0}

    longest = max(streaks, key=len)
    total_days = sum(len(streak) for streak in streaks)

    return {
        "total_days": total_days,
        "streaks": streaks,
        "longest_streak": len(longest),
    }


def get_streak_summary(quiz_data):
    """Возвращает краткое описание серий действий над вопросом."""
    streaks = calculate_streaks(quiz_data)
    if not streaks:
        return "Нет данных о действиях над вопросом."

    longest = max(streaks, key=len)
    longest_days = ", ".join(str(day) for day in longest)

    return f"Самая длинная серия: {len(longest)} дней ({longest_days})."
