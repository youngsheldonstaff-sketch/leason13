rowsize = int(input("enter the no. of rows: "))
if rowsize%2==0:
    halfdiamrow=    int(rowsize/2)
else:
    halfdiamrow=int(rowsize/2)+1
space=halfdiamrow=1
for i in range(1,halfdiamrow+1):
    for j in range(1,halfdiamrow-i+1):
        print(end=" ")
    for k in range(1,(2*i)):
        print(k,end=" ")
    print()
   

for i in range(halfdiamrow-1,0,-1):
    for j in range(1,(halfdiamrow-i+1)):
    
        print(end=" ")
    
    for k in range(1,(2*i)):
        print(k,end=" ")
        
    print()
