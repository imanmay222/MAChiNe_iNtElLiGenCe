# File I/O

#1. Search a word in the given file. 
data=True
ct=0
found=False
with open("Python/sample.txt","r") as f:
    while(data):
        data=f.readline()
        ct+=1
        li=data.split(" ")
        li=[val.lower() for val in li]
        # print(li)
        if("python" in li):
            found=True
            print(f"Python exists in line no. {ct}")
            break

if not found:
    print("Python doesn't exist in the file")




# ------------------Assignment------------------
# 1. write 5 names entered by user and write them in a file. 
with open("q1.txt","a") as f:
    for i in range(5):
        name=input("Enter the name : ")
        name=name+'\n'
        f.write(name)
        print("Name inserted")

with open("q1.txt","r") as f:
    print("List of names are : ")
    for  i in f.readlines():
        print(i)



#2. Log File I/O
with open("log.txt","a") as f:
    for i in range(5):
        log="log "+str(i)
        f.write(log+"\n")

with open("log.txt","r") as f:
    for i in f.readlines():
        print(i)


#3. List comprehension
list=[5,10,15,20,25,30]
new_list=[val  for val in list if val>15]
print(new_list)


#4. load the json data into python
import json
py_obj=dict()
with open("cities.json","r") as f:
    py_obj=json.load(f)
    print(py_obj)

with open("city.json","w") as f:
    city=input("Enter the city : ")
    population=int(input("Enter the Population : "))
    py_obj[city]=population
    json.dump(py_obj,f,indent=4,sort_keys=True)
    print("Data added successfully. ")


#5. Try catch block
try:
    f=open("anwesha.txt")
    print(f.read())
except FileNotFoundError:
    print("File not found. ")