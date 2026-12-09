# ==========================================
# 1. OPERATOR OVERLOADING (__add__, __gt__, __lt__, __eq__)
# ==========================================
def demo_operator_overloading():
    print("\n--- 1. Operator Overloading ---")

    # 1a. Overloading + (__add__)
    class Student:
        def __init__(self, marks):
            self.marks = marks

        def __add__(self, other):
            return self.marks + other.marks

    s1 = Student("Good ")
    s2 = Student("50")
    print("Total (+ operator):", s1 + s2)

    # 1b. Overloading > (__gt__)
    class GreaterCompare:
        def __init__(self, a):
            self.a = a

        def __gt__(self, other):
            return self.a > other.a

    ob1 = GreaterCompare(34)
    ob2 = GreaterCompare(21)
    if ob1 > ob2:
        print("ob1 is greater than ob2")
    else:
        print("ob2 is greater than ob1")

    # 1c. Overloading < (__lt__) and == (__eq__)
    class CustomCompare:
        def __init__(self, a):
            self.a = a

        def __lt__(self, other):
            return "ob1 is less than ob2" if self.a < other.a else "ob2 is less than or equal to ob1"

        def __eq__(self, other):
            return "Both are equal" if self.a == other.a else "Not equal"

    c1 = CustomCompare(22)
    c2 = CustomCompare(25)
    print("< comparison:", c1 < c2)

    c3 = CustomCompare(2)
    c4 = CustomCompare(2)
    print("== comparison:", c3 == c4)


# ==========================================
# 2. DELEGATION & MULTIPLE DELEGATION
# ==========================================
def demo_delegation():
    print("\n--- 2. Delegation & Multiple Delegation ---")

    # 2a. Car delegating to Engine
    class Engine:
        def start(self):
            print("Engine Started")

    class Car:
        def __init__(self):
            self.engine = Engine()

        def drive(self):
            self.engine.start()
            print("Car Moving")

    car = Car()
    car.drive()

    # 2b. Bank delegating to Account
    class Account:
        def display(self):
            print("Account Details")

    class Bank:
        def __init__(self):
            self.acc = Account()

        def show(self):
            self.acc.display()

    bank = Bank()
    bank.show()

    # 2c. Multiple delegation (Photocopier -> Printer + Scanner)
    class Printer:
        def print_doc(self):
            print("Printing Document")

    class Scanner:
        def scan_doc(self):
            print("Scanning Document")

    class Photocopier:
        def __init__(self):
            self.printer = Printer()
            self.scanner = Scanner()

        def do_work(self):
            self.printer.print_doc()
            self.scanner.scan_doc()

    copier = Photocopier()
    copier.do_work()


# ==========================================
# 3. STATIC METHODS (@staticmethod)
# ==========================================
def demo_static_methods():
    print("\n--- 3. Static Methods ---")

    class Calculator:
        @staticmethod
        def area_rectangle(length, width):
            return length * width

    class Temperature:
        @staticmethod
        def celsius_to_fahrenheit(c):
            return (c * 9 / 5) + 32

    print("Rectangle Area (10x5):", Calculator.area_rectangle(10, 5))
    print("30°C in Fahrenheit:", Temperature.celsius_to_fahrenheit(30))


# ==========================================
# 4. CONTAINER CLASSES
# ==========================================
def demo_container_classes():
    print("\n--- 4. Container Classes ---")

    # 4a. Department containing Student objects
    class Student:
        def __init__(self, name):
            self.name = name

    class Department:
        def __init__(self):
            self.students = []

        def add_student(self, student):
            self.students.append(student)

        def show(self):
            for s in self.students:
                print("Student:", s.name)

    dept = Department()
    dept.add_student(Student("Amit"))
    dept.add_student(Student("Riya"))
    dept.show()

    # 4b. Team containing Player objects
    class Player:
        def __init__(self, name):
            self.name = name

    class Team:
        def __init__(self):
            self.players = []

        def add_player(self, player):
            self.players.append(player)

        def display_team(self):
            for p in self.players:
                print("Player:", p.name)

    team = Team()
    team.add_player(Player("Virat"))
    team.add_player(Player("Rohit"))
    team.add_player(Player("Hardik"))
    team.display_team()

    # 4c. Bus containing and counting Passenger objects
    class Passenger:
        def __init__(self, name):
            self.name = name

    class Bus:
        def __init__(self):
            self.passengers = []

        def add_passenger(self, passenger):
            self.passengers.append(passenger)

        def show(self):
            for p in self.passengers:
                print("Passenger:", p.name)

    bus = Bus()
    bus.add_passenger(Passenger("Ram"))
    bus.add_passenger(Passenger("Shyam"))
    bus.show()
    print("Number of passengers are:", len(bus.passengers))


if __name__ == "__main__":
    demo_operator_overloading()
    demo_delegation()
    demo_static_methods()
    demo_container_classes()