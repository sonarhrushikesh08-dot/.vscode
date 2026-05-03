import math

number= list(map(float, input("Enter the values: ").split()))
operator= input("Enter the mathematical operator:(+,-,*,/) ")

if operator== "+":
    result = sum(number)

elif operator== "-":
    result = number[0]-sum(number[1:])

elif operator== "*":
    result = math.prod(number)

elif operator== "/":
    result = number[0]
    for num in number[1:]:
        if num== 0:
            print("NOT DEFINED")

            exit()
            result /= num
else:
    print("Invalid Operator")

print("Is equal to: ", result)            
