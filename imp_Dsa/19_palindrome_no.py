


a  =  121

number = a
reverse = 0

for i in range(len(str(a))):
    digit = number % 10
    number = number//10
    reverse = (reverse * 10) + digit  # doubt

if a == reverse:
    print("palidrome")

else:
    print("not a palindrome")


