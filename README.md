# Практикум 04. Модуль «Донорство крові» (варіант 15)

Модуль медичної системи: донор, донація, пункт забору.
**Правило:** між донаціями одного донора не менше 60 днів (рівно 60 — дозволено).

## Юз-кейси
1. Зареєструвати донора — `DonationRegistry.register_donor`
2. Зареєструвати донацію — `DonationRegistry.register_donation` (порушення → `TooSoonError`)
3. Показати дату наступної можливої донації — `DonationRegistry.next_donation_date`

## Діаграма класів

```mermaid
classDiagram
    class Donor {
        +donor_id: int
        +name: str
        +blood_group: str
    }
    class CollectionPoint {
        +name: str
        +address: str
    }
    class Donation {
        +donor: Donor
        +point: CollectionPoint
        +day: date
        +next_allowed() date
    }
    class DonationRegistry {
        -donors: dict
        -donations: list
        +register_donor(donor_id, name, blood_group) Donor
        +register_donation(donor_id, point, day) Donation
        +next_donation_date(donor_id, today) date
        +donations_of(donor_id) list
    }
    DonationRegistry "1" o-- "*" Donor : агрегація
    DonationRegistry "1" *-- "*" Donation : композиція
    Donation "*" --> "1" Donor
    Donation "*" --> "1" CollectionPoint
    DonationRegistry ..> CollectionPoint : залежність (параметр)
```

Винятки (поза діаграмою): `DonationError` ← `DuplicateDonorError`, `DonorNotFoundError`, `TooSoonError`.

## Структура
- `donation/` — модуль (нічого не друкує; дата передається параметром)
- `main.py` — демонстрація трьох юз-кейсів і випадку порушення правила
- `tests/` — pytest-тести

## Запуск
```
python main.py
pytest
```

## CI

Конвеєр GitHub Actions (`.github/workflows/ci.yml`) запускається на кожен `push` і `pull request` у `main` і має дві стадії:

1. **test** — встановлює pytest і запускає `pytest`.
2. **build** — виконується лише після успішної `test` (`needs: test`): збирає образ з `Dockerfile` і один раз запускає його (`docker run`).

Локально:
```
docker build -t blood-donation .
docker run --rm blood-donation
```
`.dockerignore` виключає з образу тести, `.git`, `.github`, `*.md` та інші файли розробки.
