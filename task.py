from dataclasses import dataclass, field, asdict
from datetime import datetime, date


PRIORITY_WEIGHT = {
    "высокий": 3,
    "средний": 2,
    "низкий": 1
}


@dataclass
class Task:
    title: str
    priority: str = "средний"
    deadline: str = ""
    done: bool = False
    created_at: str = field(
        default_factory=lambda: datetime.now().isoformat()
    )

    def deadline_date(self) -> date | None:
        if not self.deadline:
            return None

        try:
            parsed = datetime.strptime(
                self.deadline, "%Y-%m-%d"
            ).date()

            if parsed.isoformat() != self.deadline:
                return None

            return parsed
        except (ValueError, TypeError):
            return None

    def days_left(self) -> int | None:
        deadline = self.deadline_date()

        if deadline is None:
            return None

        return (deadline - date.today()).days

    def is_overdue(self) -> bool:
        days = self.days_left()
        return days is not None and days < 0

    def is_deadline_soon(self, threshold: int = 3) -> bool:
        days = self.days_left()

        return (
            days is not None
            and 0 <= days <= threshold
        )

    def sort_key(self) -> tuple:
        dl = self.days_left()
        deadline_rank = dl if dl is not None else 10**6

        return (
            self.done,
            -PRIORITY_WEIGHT.get(self.priority, 0),
            deadline_rank,
            self.created_at
        )

    def to_dict(self) -> dict:
        return asdict(self)

    @staticmethod
    def from_dict(d: dict) -> "Task":
        return Task(**d)