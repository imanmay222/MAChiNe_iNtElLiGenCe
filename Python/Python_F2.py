# check Even or odd. 
num=int(input("Enter the number : "))
if(num%2==0):
    print("Number is Even.")
else:
    print("Number is Odd .")

#sum of first n natural numbers. 
n=int(input("Enter number : "))
sum=0
for i in range(1,n+1):
    sum=sum+i
    print(i)
print("Sum of first ",n," is : ",sum)

# Factorial of a number.
def fact(n):
    fact=1
    for i in range(1,n+1):
        fact*=i
    return fact 
n=int(input("Enter the number : "))
print("Factorial of a number is : ",fact(n))


# ----------------------Assignment -----------
#1. Salary Calculation
def calculateTax(salary):
    if(salary<30000):
        return salary+0.05*salary
    elif(salary>=30000 and salary<=70000):
        return salary+0.15*salary
    else:
        return salary+0.25*salary

salary=float(input("Enter the salary : "))
print("Salary after taxes. ",calculateTax(salary))


#2. print all the eve numbers from a given range. 
def printEven(start,end):
    for i in range(start,end+1):
        if(i%2==0):
            #even
            print(i,end=' ')

start=int(input("Enter the starting range : "))
end=int(input("Enter the ending range : "))
printEven(start,end)


#3. Print digits in a number. 
def printDigits(num):
    while(num!=0):
        r=num%10
        print(r,end=" ")
        num=num//10
num=int(input("Enter the number : "))
printDigits(num)


# create a calculator .
def calc(a,b,op):
    if(op=='+'):
        print("Addition is : ",(a+b))

    elif(op=='-'):
        print("Subtraction is : ",(a-b))
    elif(op=='*'):
        print("Multiplication is : ",(a*b))
    elif(op=='/'):
        print("Division is : ",(a/b))

calc(5,10,'*')

#Check number is prime or not. 
def checkPrime(n):
    ct=0
    for i in range(1,n+1):
        if(n%i==0):
            ct+=1
    if(ct==2):
        print(n," is Prime")
    else:
        print(n," is composite")

n=int(input("Enter the number : "))
checkPrime(n)