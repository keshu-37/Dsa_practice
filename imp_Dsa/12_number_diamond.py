n = int(input("Enter the no:"))

for i in range (1,n+1):

    print( " " * (n - i) , end=" " )
    print( ((2 * i) - 1) * str(n) )
    #print("")

for i in range(n-1,0,-1):
    print( " " * (n - i) , end=" " )
    print( ((2 * i) - 1) * str(n) )
    #print("")
