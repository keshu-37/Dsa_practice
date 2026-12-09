a = "aaaa"
b = "aabb"




def freq(s):
    count = {}
    for i in s:
        if i in count:
            count[i] = count[i] + 1
        else:
            count[i]= 1
    return count

if len(a) == len(b) and freq(a) == freq(b):
    print("yes")
else:
    print("no")

# for better space complexcity use 1 dic only... (sub sting 1 from 2 )subtract 1 for every letter .. no if count < 0.