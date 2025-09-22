# 1. Employee
class Employee:
    def work(self):
        print("working...")

class Manager(Employee):
    def work(self):
        print("working")

class Developer(Employee):
    def work(self):
        print("working")


# 2. Transport 
class Transport:
    def capacity(self):
        return "Transport capacity"

class Bus(Transport):
    def capacity(self):
        return "Bus capacity: 50 passengers"

class Train(Transport):
    def capacity(self):
        return "Train capacity: 200 passengers"


# 3. Animal -> Bird, Fish
class Animal:
    def move(self):
        print("Animal moves...")

class Bird(Animal):
    def move(self):
        print("Bird flies in the sky.")

class Fish(Animal):
    def move(self):
        print("Fish swims in the water.")


# 4. Media -> Audio, Video
class Media:
    def play(self):
        print("Playing media...")

class Audio(Media):
    def play(self):
        print("Playing audio file...")

class Video(Media):
    def play(self):
        print("Playing video file...")


# 5. BankAccount
class BankAccount:
    def __init__(self, balance=0):
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount

    def get_balance(self):
        return self.__balance

    def set_balance(self, new_balance):
        if new_balance >= 0:
            self.__balance = new_balance

    def del_balance(self):
        del self.__balance


# 6. Person (private age + password check)
class Person:
    def __init__(self, age):
        self.__age = age

    def get_age(self):
        return self.__age

    def set_age(self, new_age, password):
        if password == "1234" and new_age >= 0:
            self.__age = new_age
        else:
            print("Access denied or invalid age!")

    def del_age(self):
        del self.__age


# 7. Library (private books list)
class Library:
    def __init__(self):
        self.__books = []

    def add_book(self, book):
        self.__books.append(book)

    def remove_book(self, book):
        if book in self.__books:
            self.__books.remove(book)


# 8. Vehicle -> Car, Truck
class Vehicle:
    def __init__(self, fuel):
        self.__fuel = fuel

    def get_fuel(self):
        return self.__fuel

class Car(Vehicle):
    def drive(self, distance):
        fuel_used = distance * 0.1
        print(f"Car used {fuel_used} liters fuel.")

class Truck(Vehicle):
    def drive(self, distance):
        fuel_used = distance * 0.3
        print(f"Truck used {fuel_used} liters fuel.")


# 9. Person -> Student, Teacher (private national_id)
class PersonID:
    def __init__(self, national_id):
        self.__national_id = national_id

    def check_id(self):
        return len(str(self.__national_id)) == 9

class Student(PersonID):
    pass

class Teacher(PersonID):
    pass


# 10. Device -> Laptop, Tablet
class Device:
    def __init__(self, serial_number):
        self.__serial_number = serial_number

    def get_serial_number(self):
        return self.__serial_number

class Laptop(Device):
    pass

class Tablet(Device):
    pass


# 11. Animal -> Lion, Elephant (private weight)
class AnimalWeight:
    def __init__(self, weight):
        self._weight = weight

    def get_weight(self):
        return self._weight

class Lion(AnimalWeight):
    def eat(self, food):
        self._weight += food * 0.5

class Elephant(AnimalWeight):
    def eat(self, food):
        self._weight += food * 1.2


# 12. LibraryItem -> Book, DVD
class LibraryItem:
    def __init__(self, item_id):
        self._id = item_id

    def check_id(self):
        return str(self._id).startswith("LIB")

class Book(LibraryItem):
    pass

class DVD(LibraryItem):
    pass


# 13. Transport (private capacity) -> Bus, Plane
class TransportCap:
    def __init__(self, capacity):
        self.__capacity = capacity

    def get_capacity(self):
        return self.__capacity

class BusCap(TransportCap):
    def get_capacity(self):
        return "Bus capacity: 50"

class Plane(TransportCap):
    def get_capacity(self):
        return "Plane capacity: 180"


# 14. Payment -> CashPayment, CardPayment
class Payment:
    def __init__(self, amount):
        self.__amount = amount

    def get_amount(self):
        return self.__amount

class CashPayment(Payment):
    def confirm(self):
        print(f"Cash payment of {self.get_amount()} confirmed.")

class CardPayment(Payment):
    def confirm(self):
        print(f"Card payment of {self.get_amount()} confirmed.")


# 15. Course -> OnlineCourse, OfflineCourse
class Course:
    def __init__(self):
        self.__students = []

    def get_students(self):
        return self.__students

class OnlineCourse(Course):
    def add_student(self, name):
        self.get_students().append(name)
    def remove_student(self, name):
        if name in self.get_students():
            self.get_students().remove(name)

class OfflineCourse(Course):
    def add_student(self, name):
        self.get_students().append(name.upper())  # offline uchun formatlash
    def remove_student(self, name):
        if name.upper() in self.get_students():
            self.get_students().remove(name.upper())


#  DRY dont repyut you self  yani takrorlamaslik kerak
#  VORLISLIK  yani otada bor narsa bolaga ham tegishli


#  meros olish 5 turga bolinadi! 
# 1tur: single inheritance "yagona voris olish" 
# 2tur: multilevel inheritance"kop bosqichli meros olish"
# 3tur: multiple inheritance "kop ota klasdan meros olish"
# 4tur: hierarchical inheritance "lerarxik meros olish"
# 5tur: hybrid inheritance "aralash meros olish"


# encopsulation bu yashirin qilish deyiladi va 2 turga bolinadi
# 1: prived __ 2 chiziq bn belgilanadi
# 2: protect _ 1 chiziq bn belgilanadi ba uni ozgartirsa bo'ladi


# GETTER-SETTER bu yashirin bo'lgan malumotlarni ko'rish va o'zgartiirish