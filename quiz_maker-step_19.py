# === Stage 19: История изменений ===
# Project: QuizMaker
import datetime


class QuestionHistoryEntry:
    def __init__(self, changed_field, old_value, new_value, changed_at, changed_by):
        self.changed_field = changed_field
        self.old_value = old_value
        self.new_value = new_value
        self.changed_at = changed_at
        self.changed_by = changed_by

    def to_dict(self):
        return {
            "changed_field": self.changed_field,
            "old_value": self.old_value,
            "new_value": self.new_value,
            "changed_at": self.changed_at,
            "changed_by": self.changed_by,
        }

    def __repr__(self):
        return (
            f"QuestionHistoryEntry(field={self.changed_field}, "
            f"old={self.old_value!r}, new={self.new_value!r}, "
            f"at={self.changed_at}, by={self.changed_by!r})"
        )


class QuestionHistory:
    def __init__(self):
        self.entries = []

    def add(self, changed_field, old_value, new_value, changed_by):
        entry = QuestionHistoryEntry(
            changed_field=changed_field,
            old_value=old_value,
            new_value=new_value,
            changed_at=datetime.datetime.now(),
            changed_by=changed_by,
        )
        self.entries.append(entry)
        return entry

    def get_changes_for_field(self, field):
        return [entry for entry in self.entries if entry.changed_field == field]

    def get_changes_since(self, date):
        return [entry for entry in self.entries if entry.changed_at >= date]

    def clear(self):
        self.entries = []
