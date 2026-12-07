class DonationError(Exception):
    """Базовий виняток модуля донорства."""


class DuplicateDonorError(DonationError):
    """Донор з таким id вже зареєстрований."""


class DonorNotFoundError(DonationError):
    """Донора з таким id не зареєстровано."""


class TooSoonError(DonationError):
    """Між донаціями менше мінімального інтервалу."""
