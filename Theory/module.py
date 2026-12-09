from datetime import datetime, timedelta
from functools import reduce
import math
import random
import sys
import types


# ==========================================
# HELPER: SELF-CONTAINED "mymodule" DEMO
# ==========================================
def register_demo_mymodule():
    mymodule = types.ModuleType("mymodule")

    def greet_person(name):
        print(f"Hello {name}!")

    def change_case(text):
        return text.swapcase()

    mymodule.greet_person = greet_person
    mymodule.change_case = change_case
    sys.modules["mymodule"] = mymodule


# ==========================================
# 1. IMPORTING MODULES & COMPONENTS
# ==========================================
def demo_module_imports():
    print("\n--- 1. Importing Modules & Specific Components ---")
    register_demo_mymodule()

    import mymodule as m
    from mymodule import greet_person

    m.greet_person("jay")
    print(m.change_case("We are Testing Change CASE "))
    greet_person("jayashree")


# ==========================================
# 2. BUILT-IN MIN/MAX & MATH MODULE
# ==========================================
def demo_math_module():
    print("\n--- 2. Built-in min/max & math Module ---")

    low = min(5, 10, 25)
    high = max(5, 10, 25)
    print("min:", low)
    print("max:", high)

    ceil_val = math.ceil(1.4)
    floor_val = math.floor(1.4)
    print("ceil(1.4):", ceil_val)
    print("floor(1.4):", floor_val)
    print("Factorial is", math.factorial(5))
    print("Square root is", math.sqrt(625))


# ==========================================
# 3. RANDOM MODULE
# ==========================================
def demo_random_module():
    print("\n--- 3. Random Module ---")

    rand_num = random.randint(1, 10)
    subjects = ("Python", "ADBMS", "DSA")
    my_choice = random.choice(subjects)
    print("Choice:", my_choice)
    print("Random integer (1-10):", rand_num)


# ==========================================
# 4. DATETIME MODULE
# ==========================================
def demo_datetime_module():
    print("\n--- 4. Datetime Module ---")

    print("Today:", datetime.today().date())
    print("Now:", datetime.now())
    print("Zero timedelta:", timedelta())

    now = datetime.now()
    future_date = now + timedelta(days=10)
    past_date = now - timedelta(hours=5)
    print("After 10 Days:", future_date)
    print("5 hrs before:", past_date)

    date1 = datetime(2026, 11, 1)
    date2 = datetime(2026, 12, 16)
    interval = date2 - date1
    print("Interval:", interval)


# ==========================================
# 5. FUNCTIONAL PROGRAMMING (map, filter, reduce)
# ==========================================
def demo_functional_programming():
    print("\n--- 5. Functional Programming (map, filter, reduce) ---")

    # map() with lambda
    nums = [1, 2, 3, 4]
    doubled = list(map(lambda x: x * 2, nums))
    print("Doubled:", doubled)

    # map() with str.upper
    names = ["amit", "raj", "neha"]
    upper_names = list(map(str.upper, names))
    print("Uppercase names:", upper_names)

    # filter() even numbers
    even_nums = list(filter(lambda x: x % 2 == 0, [1, 2, 3, 4, 5, 6]))
    print("Even numbers:", even_nums)

    # filter() numbers greater than 50
    above_50 = list(filter(lambda x: x > 50, [20, 55, 80, 15, 60, 54, 89]))
    print("Numbers > 50:", above_50)

    # reduce() sum of numbers
    total = reduce(lambda x, y: x + y, [1, 2, 3, 4, -7])
    print("Reduced sum:", total)


if __name__ == "__main__":
    demo_module_imports()
    demo_math_module()
    demo_random_module()
    demo_datetime_module()
    demo_functional_programming()