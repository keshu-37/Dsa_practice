l =[1,2,3,4,7,6]

def check(l):
 for i in range(1,len(l)):
    if l[i] < l[i-1]:
      return "no"
 else:
   return "yes"


print(check(l))

