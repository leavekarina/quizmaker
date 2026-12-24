# === Stage 23: Месячный отчёт ===
# Project: QuizMaker
def generate_month_report(results, current_month=None):
    if current_month is None:
        import datetime
        current_month = datetime.datetime.now()

    current_month_key = (current_month.year, current_month.month)

    def month_key(result):
        try:
            date = datetime.datetime.strptime(result["date"], "%Y-%m-%d")
            return (date.year, date.month)
        except (ValueError, KeyError):
            return None

    current_results = [r for r in results if month_key(r) == current_month_key]
    previous_results = [r for r in results if month_key(r) == ((current_month_key[0] - 1) % 12, (current_month_key[1] - 1))]

    def total_score(results_list):
        return sum(r.get("score", 0) for r in results_list)

    def total_questions(results_list):
        return len(results_list)

    def average_score(results_list):
        if not results_list:
            return 0.0
        return total_score(results_list) / len(results_list)

    def accuracy(results_list):
        correct = sum(1 for r in results_list if r.get("correct", False))
        if not results_list:
            return 0.0
        return correct / len(results_list)

    current_total = total_score(current_results)
    previous_total = total_score(previous_results)

    def change(value, baseline):
        if baseline == 0:
            return 0.0
        return (value - baseline) / abs(baseline) * 100

    report = {
        "month": current_month_key,
        "total_sessions": total_questions(current_results),
        "total_score": current_total,
        "average_score": round(average_score(current_results), 2),
        "accuracy": round(accuracy(current_results), 2),
        "previous_month": (current_month_key[0] - 1) % 12,
        "previous_total_score": previous_total,
        "previous_average_score": round(average_score(previous_results), 2),
        "previous_accuracy": round(accuracy(previous_results), 2),
        "score_change": round(change(current_total, previous_total), 2),
        "average_change": round(change(average_score(current_results), average_score(previous_results)), 2),
        "accuracy_change": round(change(accuracy(current_results), accuracy(previous_results)), 2),
    }
    return report
