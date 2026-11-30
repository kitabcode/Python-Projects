from abc import ABC, abstractmethod

class Payment(ABC):

    @abstractmethod
    def make_payment(self, amount):
        pass


class UpiPayment(Payment):

    def make_payment(self, amount):
        print(f"Payment of ₹{amount} completed using UPI")


class CardPayment(Payment):

    def make_payment(self, amount):
        print(f"Payment of ₹{amount} completed using Card")


upi = UpiPayment()
card = CardPayment()

upi.make_payment(1500)
card.make_payment(2500)
