for i in range(5):
    print(i,end=" ")
print("\n")
for i in range(0,15,1):
    print(i,end=" ")
print("\n")


for i in range(10,20,-2):
    print(i)
print("\n")

for i in range(0,10,1):
    print("*",end=" ")
print()
for j in range(0,10,1):
    print("*                 *")
for j in range(0,10,1):
    print("*",end=" ")
print()



x=int(input("Enter a value:"))
y=1
if(x%2==0):
    for i in range(1,10):
        print(i,"*",x,"=",x*y)
else:
    for i in range(1,x+1):
        print(i,"*",x,"=",x*y)
        y+=1;
    if(i==x):
        exit(0);

x="hi ello world to the        sweet and alnfd nf uhv hav vwhf9whfnowf wh"
#print(x.count(" ")+1)

cv=0
c=0
for i in x:
    if c==1:
        cv=cv+1;
    if i==" ":
        c=c+1;
    
    else:
        c=0;
print(cv+1)



import random
print(random.randint(0,15))