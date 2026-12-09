s = "My Name is Keshav"

i = len(s) - 1
end = len(s) -1

while i >= 0:
    i = i-1
    if s[i] == " ":
        print(s[i + 1 : end + 1 ], end =" ") #
        end = i - 1
print(s[0:end+ 1])
 