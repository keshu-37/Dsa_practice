Word = str(input("ENTER THE WORD >>:")) 
character = str(input("ENTER THE LETTER FOR FREQUENCY CHECK >>:"))
count = 0


for i in Word:
    if i == character :
       count += 1


print(f"frequency of '{character}' is {count}")