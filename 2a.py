def print_factor(number):
    print("the factors of this ",number,"are:")
    for i in range(1,number+1):
        if number % i == 0:
            print(i)
    
    

number= int(input("enter your number to find it's factors:"))

print_factor(number)