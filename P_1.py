#O  O   P
import copy
import math
from datetime import date


class Dog:
    species = "canis familiaris"      #class attribute
    
    def __init__(self, name, age):
        self.name = name
        self.age = age
        
    def bark(self, times):                #method: first parameter is always self
        return " ".join(["Woof!"]*times)  #join is used to join the list of strings into a single string with spaces in between
        #return f"{self.name} says " + " ".join(["Woof!"]*times)
    
d = Dog("Black", 6)
#print(d.age)
#print(d.bark(3))
#print(d.species)
#print(Dog.bark(d, 1))




class Bad:
    items = []
    def add(self, x): self.items.append(x)
    
a, b = Bad(), Bad()
a.add(1)
print(b.items)  # [1] because items is a class attribute, shared by all instances of the class

class Good:
    def __init__(self):
        self.items = []
    def add(self, x): self.items.append(x)
c, d = Good(), Good()
c.add(1)    
print(d.items)  # [] because items is an instance attribute, unique to each instance of the class

def add_item(x, bucket=[]):
    bucket.append(x)
    return bucket

#print(add_item(1), add_item(2))  # [1], [1, 2] because bucket is a default argument, shared by all calls to the function

def add_item_ok(x, bucket=None):
    if bucket is None:
        bucket = []
    bucket.append(x)
    return bucket




a = [[1, 2], [3, 4]]
b = a
c = copy.copy(a)  #shallow copy
d = copy.deepcopy(a)  #deep copy

a[0].append(99)
#print(b[0])  # [1, 2, 99] because b is a reference to a
#print(c[0])  # [1, 2, 99] because c is
#print(d[0])  # [1, 2] because d is a deep copy of a

#print(a[0])

class Vector:
    def __init__(self, x, y):
        self.x, self.y = x, y
    
    def __repr__(self):
        return f"Vector({self.x!r}, {self.y!r})"
    
    def __str__(self):
        return f"{self.x, self.y}"
    
    def __eq__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return self.x == other.x and self.y == other.y
    
    def __hash__(self):
        return hash((self.x, self.y))
    
    def __add__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x + other.x, self.y + other.y)

v = Vector(3, 6)
    
#print(v + Vector(2, 4)) # Vector(5, 10)
#print(2 * v) # TypeError: unsupported operand type(s) for *: 'int' and 'Vector'
#print(v == Vector(3, 6)) # True


class Dataset:
    def __init__(self, rows):
        self.rows = list(rows)
    
    def __len__(self):
        return len(self.rows)
    
    def __getitem__(self, i):
        return self.rows[i]
    
ds = Dataset(["a", "b", "c"])
print(len(ds), ds[1])  # 3 b



class Temperature:
    def __init__(self, celcius):
        self.celcius = celcius
        
    @property    #getter is used to get the value of the attribute, and setter is used to set the value of the attribute
    def celcius(self):
        return self._celcius
    
    @celcius.setter
    def celcius(self, value):
        if value < -273.15:
            raise ValueError("below absolute zero")
        self._celcius = value
        
    @property
    def fahrenheit(self):
        return self._celcius * 9 / 5 + 32
    
t = Temperature(25)
print(t.fahrenheit)  # 77.0
print(t.celcius)  # 25




class Person:
    count = 0
    
    def __init__(self, name, b_year):
        self.name, self.b_year = name, b_year
        Person.count += 1
        
    @classmethod
    def from_string(cls, s):
        name, year = s.split(",")
        return cls(name.strip(), int(year))
    
    @staticmethod
    def is_adult(age):
        return age >= 18
    
    @property
    def age(self):
        return date.today().year - self.b_year
                   
p0 = Person.from_string("James, 1990")
p1 = Person.from_string("John, 1995")
print(p0.name, p0.b_year, p0.is_adult(p0.age))  # James 1990
print(p1.name, p1.b_year, p1.is_adult(p1.age))  # John 1995
print(Person.count)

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
    
print(isinstance(Dog("a", "b"), Animal))  # True because Dog is a subclass of Animal
    
class A:
    def hello(self): return "A"
    
class B(A):
    def hello(self): return "B>" + super().hello()

class C(A):
    def hello(self): return "C>" + super().hello()

class D(B, C):
    def hello(self): return "D>" + super().hello()
    
print(C().hello())  # D>B>C>A because of the method resolution order (MRO) which is determined by the C3 linearization algorithm
