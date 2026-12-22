# Encapsulation

class BankAccount:

    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance

    # Getter Method
    def get_balance(self):
        return self.__balance

    # Setter Method
    def set_balance(self, amount):
        if amount >= 0:
            self.__balance = amount
        else:
            print("Invalid Balance")


# Creating Object
b = BankAccount("Rahul", 5000)

# Getting Balance
print("Balance:", b.get_balance())

# Updating Balance
b.set_balance(8000)

print("Updated Balance:", b.get_balance())