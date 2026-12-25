import math
import numpy as np




class Account:
    _next_number = 1
    
    
    def __init__(self, owner, balance=0):
        self.owner, self._balance = owner, balance
        if balance < 0:
            raise ValueError("Balance cannot be negative")
        self.number = f"ACC{Account._next_number}"
        Account._next_number += 1
        self.transactions = []
        
    
    @property
    def balance(self):
        return self._balance
    
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self._balance += amount
        self.transactions.append(f"Deposited: {amount}")
    
    
    def withdraw(self, amount):
        if amount<= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self._balance:
            raise ValueError("Insufficient Funds")
        self._balance -= amount
        self.transactions.append(f"Withdrew: {amount}")
        
    
    def __repr__(self):
        return f"DETAILS: ({self.number!r}, {self.owner!r}, {self.balance!r})"
        
    def __eq__(self, other):
        if not isinstance(other, Account):
            return NotImplemented
        return self.number == other.number
    
    def __hash__(self):
        return hash(self.number)
    
    def __lt__(self,other):
        if not isinstance(other, Account):
            return  NotImplemented
        return self._balance < other._balance
    
    def __len__(self):
        return len(self.transactions)
    

a1 = Account("Jey", 100)
a1.deposit(50)
a1.withdraw(30)
#print(a1)
#print(len(a1))
#print(a1.transactions)

class Bank:
    def __init__(self):
        self._accounts = {}  
                            
    def add(self, account):
        if not isinstance(account, Account):
            raise TypeError("expected an Account")
        if account.number in self._accounts:
            raise ValueError(f"Account {account.number} already exists")
        self._accounts[account.number] = account

    def __getitem__(self, number):               # bank["ACC-1"]
        try:
            return self._accounts[number]
        except KeyError:
            raise KeyError(f"No such account: {number}") from None

    def __len__(self):                           # len(bank)
        return len(self._accounts)

    def __iter__(self):                          # for acc in bank
        return iter(self._accounts.values())


class Animal:
    def __init__(self, name):
        self.name = name
        
    def speak(self):
        raise NotImplementedError("Subclasses must implement speak()")
    
    def __repr__(self):
        return f"{type(self.__name__)}({self.name!r})" #prints the class name and the name of the animal
    
class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name) #used to call the constructor of the parent class (Animal) to initialize the name attribute
        self.breed = breed
    
    def speak(self):
        return "woof!"
    
class Cat(Animal):
    def speak(self):
        return "meow!"
    
for a in [Dog("Buddy", "Golden Retriever"), Cat("Whiskers")]:#used to create a list of Dog and Cat objects and iterate over them
    print(f"{a.name} says {a.speak()}") 
    
