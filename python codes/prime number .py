num = int(input("enter any number:"))
p = 0
for i in range (1,num+1):
    if (num%i==0):
        p = p + 1
        break
    if p == 2:
        print("it is a prime number:",num)
    else:
        print("it is a not prime munber:",num)
