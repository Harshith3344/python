class Employee:
    def __init__(self):
        print("Employee created")

    def __del__(self):
        print("Destructer called")

def Create_obj():
    print("Making Object")
    obj = Employee()
    print("Function ended")
    return obj

print("Calling create object function")

obj = Create_obj()

print("Program end...")