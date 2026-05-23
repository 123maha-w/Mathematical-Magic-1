number = int(input("input yor number:"))

digits = len(str(number))

resultNumber = 0

temp = number 
while temp >0:
    digit = temp % 10 
    resultNumber += digit ** digits
    temp //=10

if number == resultNumber:
    print(number,"number is a armstrong number")
else:
     print(number,"number is not a armstrong number")