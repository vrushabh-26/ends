class BankAccount:
    def __init__(self, acc_no, balance):
        self.acc_no, self.balance = acc_no, balance
    def deposit(self, amt): self.balance += amt
    def withdraw(self, amt):
        if amt > self.balance: return "Insufficient funds"
        self.balance -= amt

class PaymentGateway:
    def __init__(self, username, password):
        self.username, self.password = username, password
    def authenticate(self, u, p):
        return u == self.username and p == self.password
    def process_payment(self, sender, receiver, amt):
        if self.authenticate(self.username, self.password) and \
           sender.withdraw(amt) != "Insufficient funds":
            receiver.deposit(amt)
            print(f"Processing payment of ${amt}...")
            print("Payment Successful"); return True
        return False

def main():
    username = input("Enter username:")
    password = input("Enter password:")
    gateway  = PaymentGateway(username, password)
    sender   = BankAccount("123456789", 1000.0)
    receiver = BankAccount("987654321", 500.0)

    print("Initial balance")
    print(f"Sender: {sender.balance}")
    print(f"Receiver: {receiver.balance}")

    amt = float(input("Enter the amount to transfer:"))
    if gateway.process_payment(sender, receiver, amt):
        print("Thank you for your payment")
    else:
        print("Payment unsuccessful! Please Try again")

    print("Updated Balance")
    print(f"Sender: {sender.balance}")
    print(f"Receiver: {receiver.balance}")

if __name__ == "__main__": 
    main()