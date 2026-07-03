num = int(input("enter a number :"))
factorial = 1 
if num<0:
    print("factorial dose not exist")
elif num == 0:
    print("factorial is 1")
else:
    for i in range (num , num + 1):
        factorial = factorial *i
        print("factorial is",num,"is",factorial)