s = input("enter a stings")
vowels = "aeiouAEIOU"
count = 0
for char in s:
    if char in vowels:
        count = count + 1
        print("number of vowels in a strings",count)

