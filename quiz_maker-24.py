# === Stage 24: Скользящее среднее ===
# Project: QuizMaker
from collections import deque


class MovingAverageCalculator:
    def __init__(self, window_size):
        self.window_size = max(1, int(window_size))
        self._buffer = deque(maxlen=self.window_size)

    def add(self, value):
        self._buffer.append(float(value))
        return self.calculate()

    def calculate(self):
        if not self._buffer:
            return None
        return sum(self._buffer) / len(self._buffer)


def rolling_average_by_question(question_id, scores, window_size):
    calculator = MovingAverageCalculator(window_size)
    for score in scores:
        calculator.add(score)
    return calculator.calculate()


def moving_average(series, window_size):
    calculator = MovingAverageCalculator(window_size)
    averages = []
    for value in series:
        averages.append(calculator.add(value))
    return averages
