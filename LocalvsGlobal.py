x = 10  # global variable

def show():
    x = 5  # local variable
    print("Local x:", x)

show()  # call function only once

print("Outside the function x:", x)
