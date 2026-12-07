from datetime import date

import pytest

from donation import (CollectionPoint, DonationRegistry, DonorNotFoundError,
                      DuplicateDonorError, TooSoonError)

POINT = CollectionPoint("Центр крові", "Київ")
D0 = date(2026, 1, 1)


@pytest.fixture
def reg():
    r = DonationRegistry()
    r.register_donor(1, "Коваль", "A+")
    return r


def test_register_donor(reg):
    assert reg.register_donor(2, "Шевченко", "O-").name == "Шевченко"
    with pytest.raises(DuplicateDonorError):
        reg.register_donor(2, "Інший", "B+")


def test_register_donation(reg):
    d = reg.register_donation(1, POINT, D0)
    assert d.day == D0 and d.point is POINT
    assert reg.donations_of(1) == [d]


def test_next_donation_date(reg):
    assert reg.next_donation_date(1, D0) == D0  # донацій ще не було
    reg.register_donation(1, POINT, D0)
    assert reg.next_donation_date(1, D0) == date(2026, 3, 2)


def test_too_soon_is_rejected(reg):
    reg.register_donation(1, POINT, D0)
    with pytest.raises(TooSoonError):
        reg.register_donation(1, POINT, date(2026, 1, 20))


def test_boundary_exactly_60_days(reg):
    reg.register_donation(1, POINT, D0)
    reg.register_donation(1, POINT, date(2026, 3, 2))  # рівно 60 днів — дозволено
    with pytest.raises(TooSoonError):
        reg.register_donation(1, POINT, date(2026, 4, 30))  # 59 днів — відмова


def test_unknown_donor(reg):
    with pytest.raises(DonorNotFoundError):
        reg.register_donation(99, POINT, D0)
