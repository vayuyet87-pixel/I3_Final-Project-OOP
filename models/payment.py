from abc import ABC, abstractmethod
from utils.exceptions import InvalidInputError

class Payment(ABC):
    """Abstract payment method.Each subclass decides its own fee"""

    @property
    @abstractmethod

    def name(self):
        """"Display name of the payment method"""

    @abstractmethod
    def fee(self,amount):
        """Extra charge in dollar"""

    def total(self,amount):
        return round(amount+self.fee(amount),2)

    def receipt(self,amount):
        return (f"Paid by{self.name}: ${amount:.2f}"
                f"+ fee${self.fee(amount):.2f}=${self.total(amount):.2f}")

class CashPayment(Payment):
    name="cash"

    def fee(self,amount):
        return 0.0

    

class ABAPayment(Payment):
    name="ABA"

    def fee(self,amount):
        return round(amount*0.01,2)


class WingPayment(Payment):
    name="Wing"

    def fee(self,amount):
        return round(amount*0.015,2)

def get_payment(choice):
    """Return a payment object from a text choice or raise ValueError"""

    methods={"cash":CashPayment,"aba":ABAPayment,"wing":WingPayment}
    key=choice.strip().lower()
    if key not in methods:
            raise InvalidInputError("Payment method must be cash, aba or wing.")
    return methods[key]()

