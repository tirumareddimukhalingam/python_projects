#simple calculator
print("<=<=<=<=<=<=<=<=<=<=CALCULATOR=>=>=>=>=>=>=>=>=>")
number1 = float(input("Enter your first number:"))
number2 = float(input("Enter your second number:"))
operator = input("Enter your operator/sign:")
if operator =="+" :
    print("Result Addition =",number1+number2)
elif operator =="-" :
elif operator =="*" :
    print("Result MUltiplication =",number1*number2)
elif operator =="/" :
    if number2!=0:
        print("Result Division =",number1/number2)
    else:
        print("Error:cannot divide by zero!")
elif operator =="%" :
    if number2!=0:
        print("Result Remainder =",number1%number2)
    else:
        print("Error:Undefined!")
elif operator =="//" :
    if number2!=0:
        print("Result Quotient =",number1//number2)
    else:
        print("Error:Undefined!")
else:
    print("INVALID OPERATOR/SIGN!")