from abc import ABC, abstractmethod
class Payment(ABC):
    @abstractmethod
    def process_payment(self, amount):
        pass
    def display_message(self):
        print("Payment Processing Started")
class UPI(Payment):
    def process_payment(self, amount):
        total = amount + amount * 2 / 100
        print("UPI Payment:", total)
class CreditCard(Payment):
    def process_payment(self, amount):
        total = amount + amount * 5 / 100
        print("Credit Card Payment:", total)
class NetBanking(Payment):
    def process_payment(self, amount):
        total = amount
        print("Net Banking Payment:", total)
amount = float(input("Enter the payment amount: "))
p1 = UPI()
p2 = CreditCard()
p3 = NetBanking()
for p in [p1, p2, p3]:
    p.display_message()
    p.process_payment(amount)
    print()
