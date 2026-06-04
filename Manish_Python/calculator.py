def add(n1,n2):
    return n1+n2

def subtract(n1,n2):
    return n1-n2

def multiply(n1,n2):
    return n1*n2

def divide(n1,n2):
    return n1/n2

operations={"+":add, "-":subtract, "*":multiply, "/":divide, }
should_Continue=True
while should_Continue:
    num1=float(input("What is the first number ? "))
    for operation_symbol in operations:
        print(operation_symbol)
    operator=input("Pick an operation: ")
    num2=float(input("What is the second number ? "))
    answer=operations[operator](num1,num2)
    print("The output is",answer)
    flag=input("Type 'y' to continue and 'n' to stop")
    if flag == 'n':
        should_Continue=False
        print("BYEE")




            
 
