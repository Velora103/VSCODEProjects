n=int(input("Enter a number: "))
if(n>=0 and n<=150):
    for i in range(1,n+1):
        print(i,end="")
else:
    print("Invalid input")