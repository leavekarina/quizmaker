# === Stage 25: Аномальные значения ===
# Project: QuizMaker
import statistics

def detect_anomalies(questions):
    if len(questions) < 3:
        return []
    values = [q.get('баллы', 0) for q in questions]
    median = statistics.median(values)
    mean = statistics.mean(values)
    if values:
        std_dev = statistics.pstdev(values)
    else:
        std_dev = 0
    threshold = max(1.5 * std_dev, abs(median - mean))
    anomalies = []
    for question in questions:
        value = question.get('баллы', 0)
        if abs(value - median) > threshold:
            anomalies.append(question)
    return anomalies

if __name__ == '__main__':
    sample = [
        {'текст': 'Что такое Python?', 'тема': 'Языки', 'сложность': 'Легкий', 'баллы': 10},
        {'текст': 'Столица Франции?', 'тема': 'География', 'сложность': 'Средний', 'баллы': 20},
        {'текст': '2 + 2 = ?', 'тема': 'Математика', 'сложность': 'Легкий', 'баллы': 10},
        {'текст': 'Автор Python?', 'тема': 'История', 'сложность': 'Сложный', 'баллы': 50},
        {'текст': '100 * 100 = ?', 'тема': 'Математика', 'сложность': 'Легкий', 'баллы': 10},
    ]
    outliers = detect_anomalies(sample)
    for outlier in outliers:
        print(outlier)
