import sys
import platform
import datetime
import os

print("===== PYTHON ENVIRONMENT CHECKER =====")

print("\n1. Python Information")
print("Python Version:", sys.version)
print("Python Executable:", sys.executable)

print("\n2. System Information")
print("Operating System:", platform.system())
print("Machine:", platform.machine())
print("Processor:", platform.processor())

print("\n3. Current Date and Time")
print(datetime.datetime.now())

print("\n4. Module Verification")

modules = ["math", "random", "statistics", "datetime", "os"]

for module in modules:
    try:
        __import__(module)
        print(module, "- Available")
    except ImportError:
        print(module, "- Not Available")

print("\n5. Mathematical Verification")

numbers = [10, 20, 30, 40, 50]

print("Numbers:", numbers)
print("Total:", sum(numbers))
print("Average:", sum(numbers) / len(numbers))

print("\n6. Working Directory")
print("Current Directory:", os.getcwd())

print("\nEnvironment verification completed!")
