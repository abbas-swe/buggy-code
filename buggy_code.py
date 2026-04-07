
import os

def calculate_division(numerator, denominator):
    # Bug 1: Potential division by zero
    result = numerator / denominator
    return result

def process_data(data):
    unused_variable = "This variable is never used"
    # Bug 2: Hardcoded sensitive information
    password = "admin123"
    if data == password:
        print("Access granted")
    else:
        print("Access denied")
    return data

if __name__ == "__main__":
    print(calculate_division(10, 2))
    print(calculate_division(5, 0)) # This will cause a ZeroDivisionError at runtime
    process_data("test_data")
    process_data("admin123")
