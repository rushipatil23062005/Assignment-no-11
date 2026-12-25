no = int(input("enter the no.:"))

if no <= 1:
    print("this values is prime number:")
else:
    print("this values is not prime number:")    

if no <= 1:
    print("not prime")
else:
 for i in range(2, no):
    if no % i == 0:
        print("not prime")
    break
 else:
    print("prime")