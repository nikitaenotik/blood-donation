from dataclasses import dataclass
from datetime import date, timedelta

MIN_INTERVAL_DAYS = 60


@dataclass(frozen=True)
class CollectionPoint:
    name: str
    address: str


@dataclass
class Donor:
    donor_id: int
    name: str
    blood_group: str


@dataclass(frozen=True)
class Donation:
    donor: Donor
    point: CollectionPoint
    day: date

    def next_allowed(self) -> date:
        """Найраніша дата наступної донації після цієї."""
        return self.day + timedelta(days=MIN_INTERVAL_DAYS)
