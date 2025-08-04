def factorial(n):
    if(n==0):
         return 1
    return n*factorial(n-1)
     
a=input("Enter any number")
n=int(a)

print(factorial(n))    
 

