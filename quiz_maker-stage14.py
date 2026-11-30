# === Stage 14: Быстрые фильтры ===
# Project: QuizMaker
from datetime import datetime, timedelta

TODAY = datetime.now()
WEEK_AGO = TODAY - timedelta(days=7)


def _parse_record(record):
    return (
        record.get("created", TODAY),
        record.get("due", TODAY),
    )


def _is_overdue(record):
    created, due = _parse_record(record)
    return due < TODAY


def _is_this_week(record):
    created, due = _parse_record(record)
    return WEEK_AGO <= created <= TODAY


def filter_today(records):
    return [r for r in records if _is_this_week(r)]


def filter_this_week(records):
    return [r for r in records if _is_this_week(r)]


def filter_overdue(records):
    return [r for r in records if _is_overdue(r)]


def fast_filters(records):
    return {
        "today": filter_today(records),
        "this_week": filter_this_week(records),
        "overdue": filter_overdue(records),
    }
