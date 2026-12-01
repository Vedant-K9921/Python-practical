# ==========================================
# 1. BASIC FUNCTIONS, PARAMETERS & ARGUMENTS
# ==========================================
def demo_functions_and_arguments():
    print("\n--- 1. Basic Functions, Parameters & Arguments ---")

    def say_morning():
        print("Good Morning")

    def get_greeting():
        return "Hello from a function"

    def greet_user(name):
        return f"Hello, {name}"

    def greet_default(name="friend"):
        print("Hello", name)

    def describe_pet(animal, name):
        print("I have a", animal)
        print(f"My {animal}'s name is {name}")

    def pos_only(name, /):
        print("Hello", name)

    def kw_only(*, name):
        print("Hello", name)

    def show_args(*args):
        print("First argument:", args[0])
        print("Second argument:", args[1])
        print("All arguments:", args)
        print("Argument Type is:", type(args))

    def find_max(*num):
        if len(num) == 0:
            return None
        max_val = num[0]
        for item in num:
            if item > max_val:
                max_val = item
        return max_val

    def show_kwargs(**myvar):
        print("Argument Type is:", type(myvar))
        print("Name:", myvar["name"])
        print("Age:", myvar["age"])
        print("All data:", myvar)

    def div_info(title, *args, **kwargs):
        print(title)
        print("CR is", args[0], "\nLR is", args[1])
        print("Positional arguments:", args)
        print("Keyword arguments:", kwargs)

    say_morning()
    print(get_greeting())
    print(greet_user("Jayashree"))
    greet_default("Trisha")
    greet_default()
    describe_pet(name="Lucky", animal="Cat")
    pos_only("Jayashree")
    kw_only(name="Vihan")
    show_args(12, 23, "jay")
    print("Max number:", find_max(3, 12, 32, 9, 21))
    print("Max string:", find_max("arush", "Payal", "zarina", "Yogesh"))
    show_kwargs(name="Tejas", age=21, city="Pune")
    div_info("Div A Info", "Chintamani", "Bhavya", age=24, city="Pune")


# ==========================================
# 2. SCOPE, LEGB RULE, GLOBAL & NONLOCAL
# ==========================================
scope_x = "global"


def demo_scope_and_legb():
    print("\n--- 2. Scope, LEGB Rule, global & nonlocal ---")

    def local_demo():
        local_val = 300
        print("Local value:", local_val)

    def legb_demo():
        x = "enclosing"

        def inner():
            x = "local"
            print("Inner:", x)

        inner()
        print("Outer:", x)

    def modify_global():
        global scope_x
        scope_x = "modified by global"

    def modify_nonlocal():
        x = "enclosing"

        def inner():
            nonlocal x
            x = "modified by nonlocal"

        inner()
        print("Enclosing after nonlocal:", x)

    local_demo()
    legb_demo()
    print("Global before:", scope_x)
    modify_global()
    print("Global after:", scope_x)
    modify_nonlocal()


# ==========================================
# 3. NESTED FUNCTIONS, CLOSURES & FIRST-CLASS FUNCTIONS
# ==========================================
def demo_nested_closures_and_first_class():
    print("\n--- 3. Nested Functions, Closures & First-Class Functions ---")

    def outer_message():
        message = "Hello from outer"

        def inner():
            print(message)

        inner()

    def operation_factory(op):
        def add(a, b):
            return a + b

        def mul(a, b):
            return a * b

        if op == "add":
            return add
        return mul

    def multiplier(factor):
        def inner(number):
            return number * factor

        return inner

    def add(x, y):
        return x + y

    def mul(x, y):
        return ("Multiplication is", x * y)

    def calculate(func, x, y):
        return func(x, y)

    def greeting_factory(name):
        def hello():
            return f"Hello, {name}!"

        return hello

    outer_message()
    op_fn = operation_factory("mul")
    print("Factory mul(3, 4):", op_fn(3, 4))

    double = multiplier(2)
    triple = multiplier(3)
    print("Double 5:", double(5))
    print("Triple 5:", triple(5))

    print("Addition is", calculate(add, 8, 20))
    print(calculate(mul, 4, 5))

    greet_atlantis = greeting_factory("Atlantis")
    print(greet_atlantis())


# ==========================================
# 4. DECORATORS
# ==========================================
def demo_decorators():
    print("\n--- 4. Decorators ---")

    def my_decorator(func):
        def wrapper():
            print("Before function call")
            func()
            print("After function call")

        return wrapper

    @my_decorator
    def say_hello():
        print("Hello!")

    def repeat(n):
        def decorator(func):
            def wrapper(*args, **kwargs):
                for _ in range(n):
                    func(*args, **kwargs)

            return wrapper

        return decorator

    @repeat(3)
    def greet_students(name):
        print("Hello", name)

    def make_pretty(func):
        def inner():
            print("I got decorated")
            func()

        return inner

    def ordinary_manual():
        print("I am ordinary")

    @make_pretty
    def ordinary_decorated():
        print("I am ordinary")

    say_hello()
    greet_students("Students")
    decorated = make_pretty(ordinary_manual)
    decorated()
    ordinary_decorated()


# ==========================================
# 5. GENERATORS & GENERATOR EXPRESSIONS
# ==========================================
def demo_generators():
    print("\n--- 5. Generators & Generator Expressions ---")

    def count_up_to(n):
        count = 1
        while count <= n:
            yield count
            count += 1

    print("Count up to 5:", list(count_up_to(5)))

    list_comp = [x * x for x in range(5)]
    gen_exp = (x * x for x in range(5))
    print("List comprehension:", list_comp)
    print("Generator object:", gen_exp)
    print("Generator values:", list(gen_exp))

    total_squares = sum(x * x for x in range(5))
    print("Sum of squares (0..4):", total_squares)

    def fibonacci():
        a, b = 0, 1
        while True:
            yield a
            a, b = b, a + b

    fib_gen = fibonacci()
    first_20_fib = [next(fib_gen) for _ in range(20)]
    print("First 20 Fibonacci numbers:", first_20_fib)


if __name__ == "__main__":
    demo_functions_and_arguments()
    demo_scope_and_legb()
    demo_nested_closures_and_first_class()
    demo_decorators()
    demo_generators()