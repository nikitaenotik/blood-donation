from datetime import date

from .errors import DonorNotFoundError, DuplicateDonorError, TooSoonError
from .models import CollectionPoint, Donation, Donor


class DonationRegistry:
    def __init__(self) -> None:
        self._donors: dict[int, Donor] = {}
        self._donations: list[Donation] = []

    def register_donor(self, donor_id: int, name: str, blood_group: str) -> Donor:
        """Юз-кейс 1: зареєструвати донора."""
        if donor_id in self._donors:
            raise DuplicateDonorError(f"Донор {donor_id} вже зареєстрований")
        donor = Donor(donor_id, name, blood_group)
        self._donors[donor_id] = donor
        return donor

    def register_donation(self, donor_id: int, point: CollectionPoint, day: date) -> Donation:
        """Юз-кейс 2: зареєструвати донацію (не раніше ніж через 60 днів після попередньої)."""
        donor = self._get_donor(donor_id)
        allowed = self.next_donation_date(donor_id, day)
        if day < allowed:
            raise TooSoonError(
                f"Донор {donor.name}: наступна донація можлива з {allowed}, а не {day}"
            )
        donation = Donation(donor, point, day)
        self._donations.append(donation)
        return donation

    def next_donation_date(self, donor_id: int, today: date) -> date:
        """Юз-кейс 3: дата наступної можливої донації (today, якщо донацій ще не було)."""
        self._get_donor(donor_id)
        last = self._last_donation(donor_id)
        return last.next_allowed() if last else today

    def donations_of(self, donor_id: int) -> list[Donation]:
        return [d for d in self._donations if d.donor.donor_id == donor_id]

    def _last_donation(self, donor_id: int) -> Donation | None:
        own = self.donations_of(donor_id)
        return max(own, key=lambda d: d.day) if own else None

    def _get_donor(self, donor_id: int) -> Donor:
        try:
            return self._donors[donor_id]
        except KeyError:
            raise DonorNotFoundError(f"Донора {donor_id} не знайдено") from None
