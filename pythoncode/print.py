print("We are learning python programming language")

print("we are learning how to use print statement ")   # this is a inbuild function

# Two type variable 1 global variable 2 local variable
a = 10 # global variable  this is not mapped to any function, loop or any class code ( common variable any one can use )

print("The first variable is :",a)
a = a+5
print("The first variable is :",a)

def func():
    b = 20 # local variable and only the specific function where is it defined can use it
    print("The second variable is :",b)
    print (" calling a inside the function ", a)  

func()

print(b)  # this will fail becuase this is not call with in the function 


print(a)