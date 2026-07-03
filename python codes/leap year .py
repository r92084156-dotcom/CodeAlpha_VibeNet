year = int(input("ente a year:"))
if (year %400 == 0):
    print("it is a leap year")
if(year %100 == 0):
    print("it is not a leap year:")
if (year %4 == 0):
    print("it is a leap year:")
else:
    print("it is not a leap year:")