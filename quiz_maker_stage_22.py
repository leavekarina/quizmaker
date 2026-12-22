# === Stage 22: Недельный отчёт ===
# Project: QuizMaker
from datetime import datetime


def _format_week_start(date):
    return date.replace(day=1)


def _dates_in_week(date):
    start = _format_week_start(date)
    end = start + __import__('datetime').timedelta(days=6)
    return [start + __import__('datetime').timedelta(days=i) for i in range(7)]


def _day_label(day):
    names = ['Пн', 'Вт', 'Ср', 'Чт', 'Пт', 'Сб', 'Вс']
    return names[day.weekday()]


def _build_header(date):
    week = _dates_in_week(date)
    lines = [f'Викторина за неделю {_dates_in_week(date)[0].isoformat()} - {_dates_in_week(date)[6].isoformat()}']
    lines.append('Тема'.ljust(15) + 'Сложность'.ljust(10) + 'Вопросов'.ljust(10) + 'Ответов'.ljust(10) + 'Баллов'.ljust(10))
    lines.append('-' * 65)
    lines.append(_day_label(week[0]).ljust(6) + ' '.join(_dates_in_week(date)[i].strftime('%d').ljust(4) for i in range(7)))
    header = ' '.join(_day_label(week[i]).ljust(6) for i in range(7))
    lines.append(header)
    lines.append('-' * 65)
    return lines


def _build_rows(questions, answers):
    rows = []
    for q in questions:
        theme = (q.get('тема') or '').strip()[:15]
        difficulty = (q.get('сложность') or '').strip()[:10]
        day = q.get('дата') or _dates_in_week(datetime.now())[0]
        count = sum(1 for a in answers if a.get('вопрос_id') == q.get('id'))
        score = sum(a.get('баллы') or 0 for a in answers if a.get('вопрос_id') == q.get('id'))
        row = [theme, difficulty, str(q.get('баллы') or 0), str(count), str(score)]
        row = [cell.ljust(15 if i < 2 else 10) for i, cell in enumerate(row)]
        rows.append(' '.join(row))
    return rows


def weekly_report(questions, answers, date=None):
    date = date or datetime.now()
    lines = _build_header(date)
    lines.extend(_build_rows(questions, answers))
    total_questions = len(questions)
    total_answers = len(answers)
    total_score = sum(a.get('баллы') or 0 for a in answers)
    lines.append('-' * 65)
    lines.append(f'Итого: вопросов {total_questions}, ответов {total_answers}, баллов {total_score}')
    return '\n'.join(lines)
