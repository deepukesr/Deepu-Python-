num = int(input("Enter the number: "))
sum_dig = 0

while num>0:
    dig = num%10
    sum_dig+=dig
    num//=10
print("Sum of Digit: ",sum_dig)