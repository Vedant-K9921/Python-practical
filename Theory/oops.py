import math

# ==========================================
# 1. CLASSES, OBJECTS, ATTRIBUTES & METHODS
# ==========================================
def demo_classes_and_objects():
    print("\n--- 1. Classes, Objects, Attributes & Methods ---")

    class Greeting:
        def __init__(self, name):
            self.name = name

        def greet(self):
            print(f"Hello, {self.name}!")

    class StudentBasic:
        def __init__(self):
            self.rollno = 301
            self.name = "Rakhi"

    obj = Greeting("Jayashree")
    print("Object created! Name:", obj.name)
    obj.greet()

    s1 = StudentBasic()
    print("Rollno:", s1.rollno)
    print("Name:", s1.name)


# ==========================================
# 2. DATA MEMBER TYPES
# ==========================================
def demo_data_members():
    print("\n--- 2. Data Member Types ---")

    class StudentData:
        college = "IMCC"  # Class data member

        def __init__(self, name, marks):
            self.name = name        # Instance data member
            self._marks = marks     # Conventionally protected/private attribute

        def display(self):
            print("College:", StudentData.college)
            print("Name:", self.name)
            print("Marks:", self._marks)

    s1 = StudentData("Amit", 85)
    s2 = StudentData("Neeta", 44)

    print("Object 1 info:")
    s1.display()
    print("\nObject 2 info:")
    s2.display()


# ==========================================
# 3. ENCAPSULATION (GETTERS, SETTERS, PROPERTY)
# ==========================================
def demo_encapsulation():
    print("\n--- 3. Encapsulation ---")

    # 3a. Getter & Setter methods with validation
    class StudentMarks:
        def __init__(self):
            self._marks = 0

        def get_marks(self):
            return self._marks

        def set_marks(self, marks):
            if 0 <= marks <= 100:
                self._marks = marks
            else:
                print("Invalid Marks")

    sm = StudentMarks()
    print("Before setter:", sm.get_marks())
    sm.set_marks(95)
    print("After setter:", sm.get_marks())

    # 3b. @property decorator
    class StudentPropertyDecorator:
        def __init__(self):
            self._marks = 0

        @property
        def marks(self):
            return self._marks

        @marks.setter
        def marks(self, value):
            if 0 <= value <= 100:
                self._marks = value
            else:
                print("Invalid Marks")

    sp = StudentPropertyDecorator()
    sp.marks = 80
    print("Marks via @property:", sp.marks)

    # 3c. Built-in property() function
    class EmployeePropertyFunc:
        def __init__(self, name, age):
            self._name = name
            self._age = age

        def get_name(self):
            return self._name

        def set_name(self, name):
            self._name = name

        def get_age(self):
            return self._age

        def set_age(self, age):
            self._age = age

        name = property(get_name, set_name, doc="Employee name")
        age = property(get_age, set_age, doc="Employee age")

    emp = EmployeePropertyFunc("Bhavana", 24)
    print("Initial Employee:", emp.name, emp.age)
    emp.name = "Archana"
    emp.age = 23
    print("Updated Employee:", emp.name, emp.age)

    # 3d. Student Result System using encapsulation
    class StudentResultSystem:
        def __init__(self):
            self._name = ""
            self._python = 0
            self._dsa = 0
            self._adbms = 0

        def set_marks(self, name, python, dsa, adbms):
            self._name = name
            self._python = python
            self._dsa = dsa
            self._adbms = adbms

        def get_result(self):
            total = self._python + self._dsa + self._adbms
            percentage = math.ceil(total / 3)
            print("Name:", self._name)
            print("Python:", self._python)
            print("DSA:", self._dsa)
            print("ADBMS:", self._adbms)
            print("Total:", total)
            print("Percentage:", percentage)

    res = StudentResultSystem()
    res.set_marks("Sneha", 85, 90, 88)
    res.get_result()


# ==========================================
# 4. CONSTRUCTORS, DESTRUCTORS, @CLASSMETHOD & FILE HANDLING
# ==========================================
def demo_lifecycle_and_files():
    print("\n--- 4. Constructors, Destructors, @classmethod & File Handling ---")

    class TrackedStudent:
        count = 0

        def __init__(self, name):
            self.name = name
            TrackedStudent.count += 1
            print(f"Constructor called for {self.name}")

        def __del__(self):
            TrackedStudent.count -= 1
            print(f"Destructor called for {self.name}")

        @classmethod
        def total_students(cls):
            print("Total active objects:", cls.count)

    s1 = TrackedStudent("A")
    s2 = TrackedStudent("B")
    TrackedStudent.total_students()

    del s2
    TrackedStudent.total_students()
    del s1

    # File handling using constructor & destructor
    class ReportFile:
        def __init__(self, filename):
            self.filename = filename
            self.file = open(filename, "w")
            print("File Opened")

        def write_data(self, text):
            self.file.write(text)

        def __del__(self):
            if hasattr(self, "file") and not self.file.closed:
                self.file.close()
                print("File Closed")

    report = ReportFile("report.txt")
    report.write_data("Python OOP Constructor & Destructor Example")
    report.file.flush()

    with open("report.txt", "r") as f:
        print("File content:", f.read())

    del report


# ==========================================
# 5. INHERITANCE (SIMPLE, MULTIPLE, MRO, MULTILEVEL)
# ==========================================
def demo_inheritance():
    print("\n--- 5. Inheritance ---")

    # 5a. Simple inheritance
    class Parent:
        def parent_method(self):
            print("Calling parent method")

    class Child(Parent):
        def child_method(self):
            print("Calling child method")

    c = Child()
    c.child_method()
    c.parent_method()

    # 5b. Multiple inheritance & MRO
    class Father:
        def skill(self):
            print("Father's skill: Gardening")

    class Mother:
        def skill(self):
            print("Mother's skill: Cooking")

    class HybridChild(Father, Mother):
        pass

    hc = HybridChild()
    print("MRO order:", [cls.__name__ for cls in HybridChild.__mro__])
    hc.skill()  # Follows MRO (Father first)

    # 5c. Diamond problem with super()
    class A:
        def show(self):
            print("Class A")

    class B(A):
        def show(self):
            print("Class B")
            super().show()

    class C(A):
        def show(self):
            print("Class C")
            super().show()

    class D(B, C):
        def show(self):
            print("Class D")
            super().show()

    d = D()
    d.show()

    # 5d. Multilevel inheritance
    class Person:
        def set_name(self, name):
            self.name = name

    class CourseStudent(Person):
        def set_course(self, course):
            self.course = course

    class PlacedStudent(CourseStudent):
        def set_company(self, company):
            self.company = company

        def display(self):
            print(f"Name: {self.name}, Course: {self.course}, Company: {self.company}")

    ps = PlacedStudent()
    ps.set_name("Naveen")
    ps.set_course("MCA")
    ps.set_company("TCS")
    ps.display()


if __name__ == "__main__":
    demo_classes_and_objects()
    demo_data_members()
    demo_encapsulation()
    demo_lifecycle_and_files()
    demo_inheritance()