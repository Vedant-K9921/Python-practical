# ==========================================
# 1. BASIC TRY-EXCEPT & SPECIFIC EXCEPTIONS
# ==========================================
def demo_basic_exceptions():
    print("\n--- 1. Basic Try-Except & Specific Exceptions ---")

    # Generic except
    try:
        print(undefined_var)
    except Exception:
        print("An exception occurred")

    # Specific NameError
    try:
        print(undefined_var)
    except NameError:
        print("Variable is not defined")
    except Exception:
        print("Something else went wrong")

    # Division by zero
    try:
        a = 10
        b = 0
        c = a / b
        print(c)
    except ZeroDivisionError:
        print("Cannot divide by zero")

    # FileNotFoundError
    try:
        with open("test.txt", "r") as file:
            data = file.read()
            print(data)
    except FileNotFoundError:
        print("File not found.")


# ==========================================
# 2. MULTIPLE EXCEPTIONS
# ==========================================
def demo_multiple_exceptions():
    print("\n--- 2. Multiple Exceptions ---")

    # Separate except blocks
    try:
        num = int(input("Enter a number for 100/num: "))
        print("Result:", 100 / num)
    except ZeroDivisionError:
        print("Division by zero")
    except ValueError:
        print("Invalid Input")

    # Single except block catching a tuple of exceptions
    try:
        num = int(input("Enter another number for 100/num: "))
        result = 100 / num
        print("Result:", result)
    except (ValueError, ZeroDivisionError):
        print("Invalid operation.")


# ==========================================
# 3. ELSE & FINALLY BLOCKS
# ==========================================
def demo_else_and_finally():
    print("\n--- 3. Else & Finally Blocks ---")

    # Transaction with finally
    try:
        print("Processing Transaction")
        amount = int(input("Enter transaction amount: "))
        if amount > 10000:
            print("Transaction Approved")
        else:
            print("Transaction Pending Approval (<= 10000)")
    except ValueError:
        print("Transaction Failed: Invalid amount")
    finally:
        print("Thank You")

    # try-except-else-finally together
    try:
        num = int(input("Enter a number for 50/num: "))
        result = 50 / num
    except ZeroDivisionError:
        print("Cannot divide by zero.")
    except ValueError:
        print("Enter integer only.")
    else:
        print("Result:", result)
    finally:
        print("Thank you for using the program.")


# ==========================================
# 4. EXCEPTION OBJECTS & RAISING EXCEPTIONS
# ==========================================
def demo_raising_and_objects():
    print("\n--- 4. Exception Objects & Raising Exceptions ---")

    # Inspecting exception object
    try:
        _ = 10 / 0
    except ZeroDivisionError as e:
        print("Exception Message:", e)

    # Withdrawal validation
    balance = 10000.0
    try:
        amount = float(input("Enter withdrawal amount: "))
        if amount <= 0:
            raise ValueError("Amount must be positive")
        if amount > balance:
            raise Exception("Insufficient Balance")
        balance -= amount
        print("Withdrawal Successful")
        print("Remaining Balance:", balance)
    except ValueError as e:
        print("ValueError:", e)
    except Exception as e:
        print("Error:", e)

    # Password validation
    try:
        password = input("Enter password (min 8 chars): ")
        if len(password) < 8:
            raise ValueError("Password must contain at least 8 characters")
        print("Valid Password")
    except ValueError as e:
        print(e)

    # Age validation
    try:
        age = int(input("Enter Age: "))
        if age < 18:
            raise ValueError("Age must be 18 or above")
        print("Eligible")
    except ValueError as e:
        print("Error:", e)


# ==========================================
# 5. NESTED TRY-EXCEPT & STUDENT REPORT
# ==========================================
def demo_nested_and_report():
    print("\n--- 5. Nested Try-Except & Student Report ---")

    # Nested try-except
    try:
        raw_input = input("Enter number for nested division (100/num): ")
        num = int(raw_input)
        try:
            result = 100 / num
            print("Result:", result)
        except ZeroDivisionError:
            print("Cannot divide by zero.")
    except ValueError:
        print("Invalid input.")

    # Student report with validation, else, and finally
    try:
        roll = int(input("Enter Roll Number: "))
        name = input("Enter Name: ")
        marks = float(input("Enter Marks: "))

        if marks < 0 or marks > 100:
            raise ValueError("Marks should be between 0 and 100")

        if marks >= 75:
            grade = "A"
        elif marks >= 60:
            grade = "B"
        elif marks >= 40:
            grade = "C"
        else:
            grade = "F"
    except ValueError as e:
        print("Error:", e)
    else:
        print("\nStudent Report")
        print("Roll No :", roll)
        print("Name    :", name)
        print("Marks   :", marks)
        print("Grade   :", grade)
    finally:
        print("Record Processing Completed")


if __name__ == "__main__":
    demo_basic_exceptions()
    demo_multiple_exceptions()
    demo_else_and_finally()
    demo_raising_and_objects()
    demo_nested_and_report()