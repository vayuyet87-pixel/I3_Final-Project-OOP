from models.payment import get_payment

for method in ["cash", "aba", "wing"]:
    print(get_payment(method).receipt(12))