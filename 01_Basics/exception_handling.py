def divide_numbers(a, b):
    try:
        result = a / b
        print("Result:", result)

    except ZeroDivisionError:
        print("Error: Cannot divide by zero")

    except TypeError:
        print("Error: Invalid input type")

    finally:
        print("Division operation completed")


divide_numbers(20, 5)
divide_numbers(10, 0)
