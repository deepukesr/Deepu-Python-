def is_armstrong(num):
    temp = num
    sum_dig = 0
    while temp>0:
        digit = temp%10
        sum_dig +=digit**3
        temp//=10
    return sum_dig == num

def palindrome(num):
    return str(num) == str(num)[::-1]


num = int(input("enter a number: "))
if is_armstrong(num):
    print(num, "is armstrong number")
else:
    print(num, "is not armstrong number")

if palindrome(num):
    print(num, "is palindrome.")
else:
    print(num, "is not palindrome.")
