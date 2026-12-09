n = "kesshav"
b = list(n)
count  = {}



for i in b:
    if i in count:
        count[i] = count[i] + 1
    else:
        count[i] = 1
a = str(input("Check the frequency of letter 'kesshav' >>> Press Letters:"))      
print(f"frequency of {a} is {count[a]}")