from datetime import date

from donation import CollectionPoint, DonationError, DonationRegistry

registry = DonationRegistry()
point = CollectionPoint("Центр крові №1", "м. Київ, вул. Госпітальна, 1")
today = date(2026, 12, 7)

print("=== Юз-кейс 1: зареєструвати донора ===")
donor = registry.register_donor(1, "Коваль Олена", "A(II) Rh+")
print(f"Зареєстровано: {donor.name}, група {donor.blood_group}")

print("\n=== Юз-кейс 2: зареєструвати донацію ===")
d = registry.register_donation(1, point, today)
print(f"Донація {d.donor.name}: {d.day}, пункт «{d.point.name}»")

print("\n=== Порушення правила (менше 60 днів) ===")
try:
    registry.register_donation(1, point, date(2027, 1, 15))
except DonationError as e:
    print(f"Відмова ({type(e).__name__}): {e}")

print("\n=== Юз-кейс 3: дата наступної донації ===")
print(f"Наступна можлива донація: {registry.next_donation_date(1, today)}")
