#1. take name and age, and print the sentence. 
name=input("Enter the name : ")
age=int(input("Enter the age : "))
print("Hello "+name+" you are "+str(age)+" years old")

#2. Take 2 numbers and find there sum,difference,product and Quotient
num1=float(input("Enter the number 1 : "))
num2=float(input("Enter the number 2 : "))
print("Sum of "+str(num1) + " and"+ str(num2)+" is",(num1+num2))
print("Difference of "+str(num1) + " and"+ str(num2)+" is",(num1-num2))
print("Product of "+str(num1) + " and"+ str(num2)+" is",(num1*num2))
print("Quotient of "+str(num1) + " and"+ str(num2)+" is",(num1/num2))

#3. take input 2 integer and 1 float , convert all them into float and find there average.
a=int(input("Enter the number 1 : "))
b=int(input("Enter the number 2 : "))
c=float(input("Enter the number 3 : "))
a=float(a)
b=float(b)
print("Average of the numbers are : ",(a+b+c)/3)


#6. Swap 2 numbers 
x=int(input("Enter the number 1 : "))
y=int(input("Enter the number 2 : "))
print("Number before swapping : "+str(x)+" "+str(y))
x=x+y
y=x-y
x=x-y
print("Number after swapping : "+str(x)+" "+str(y))


#7. Take input from user to convert the celcius to farenheit. 
c=input("Enter the temperature in Celcius : ")
c=float(c)
print("Farenheit equivalent is : ",(c*(9/5)+32))


#8. Take a decimal input and represent the integer part and fractional part separately. 
num=float(input("Enter the decimal number : "))
num=str(num).split('.')
print("Integer part is : "+num[0])
print("Fractional part is : ."+num[1])
