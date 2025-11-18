def myfunction():
    print("This is is my first function")
myfunction()
myfunction()
myfunction()

# function with parameters
def students(name,age,gender):
    print(f"student name is {name}")
    print(f"Student age is {age}")
    print(f"Student gender is {gender}")
students("Erick",20,"male")
students("Abigael",19,"Female")

#function with return values
def add_numbers(a,b):
    return a+b
result=add_numbers(3,9)
print(result)