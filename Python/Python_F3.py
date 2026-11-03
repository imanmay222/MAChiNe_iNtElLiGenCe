#1. course , name problem 
info = [
    ("Alice", "Math"),
    ("Bob", "Science"),
    ("Alice", "Science"),
    ("Charlie", "Math"),
    ("Bob", "Math"),
    ("Alice", "English"),
    ("Charlie", "English"),
]

# listing all unique courses
set_=set()
for i in info:
    set_.add(i[1])
print("List of unique courses are : ",list(set_))

#Student enrolled in english
enr_=list()
for i in info:
    if(i[1]=="English"):
        enr_.append(i[0])
print("List of student is : ",enr_)

#create a dictionary of students and set of courses. 
stud=dict()
for i in info:
    if(i[0] not in stud):
        stud.update({i[0]:set()})
    s=stud.get(i[0])
    s.add(i[1])
    stud[i[0]]=s
print(stud)


# --------------------------Assignment Q List,Set ,Tuple,Dictionary------------------
#1. Check String is pallindrome or not. 
def checkPalindrome(str_):
    left=0
    right=len(str_)-1
    while(left<right):
        if(str_[left]!=str_[right]):
            return False
        left+=1
        right-=1
    return True

str_=input("Enter the string : ")
if(checkPalindrome(str_)):
    print("String is palindrome")
else:
    print("String is not palindrome")

#2. Compute all average in the list . 

def Avg_(li):
    sum=0
    for i in li:
        sum+=i
    return sum/len(li)
list=eval(input("Enter the list : "))
print("Average of the number is : ",Avg_(list))


#3. given 2 lists, merge and sort the results. 
def merge_Sort(li1,li2):
    li1.extend(li2)
    li1.sort()
    return li1
li1=[1,4,5,8]
li2=[2,3,6,7]
print("List merged and sorted is : ",merge_Sort(li1,li2))


#4. give a tuple, create 2 different tuple one containig even number and other containing odd number. 
tup=eval(input("Enter the tuple : "))
tup_even=tuple()
tup_odd=tuple()

for i in tup:
    if(i%2==0):
        tup_even+=(i,)
    else:
        tup_odd+=(i,)
print("Even Tuple : ",tup_even)
print("Odd Tuple : ",tup_odd)

#5. create a menu to print the student dictionary(name,marks)

def addStudent(dict,name,marks):
    

#6. create a dictionary that maps each word with it's word length. List is given containing words. 
def mapLength(list):
    d=dict()
    for i in list:
        d[i]=len(i)
    return d

list=["apple","kiwi"]
print("The dictionary : ",mapLength(list))


#7. print number of spaces in the string. 
def countSpace(str_):
    ct=0
    for i in str_:
        if(i==' '):
            ct+=1
    return ct
str_="hello manmay "
print("Number of spaces : ",countSpace(str_))


#8. wap to check if 2 lists share a common element. 
def checkCommonEle(li1,li2):
    for i in li1:
        if(i in li2):
            return True
    return False
li1=[1,2,3,4]
li2=[5,6,7,4]
if(checkCommonEle(li1,li2)):
    print("There is common element exists. ")
else:
    print("There exists no common element. ")



#Print all elements that appears more than once in the list.
def printDuplicate(li):
    s=set()
    dup=[]
    for i in li:
        if(i not in s):
            s.add(i)
        elif(i in s and i not in dup):
            dup.append(i)
            print(i)

list=[1,1,2,3,4,4,5,6,7,8,8,8]
print("Duplicate elements  occuring more than once are : ")
printDuplicate(list)


#Count of unique characters and print all of them.
def countUnique(str_):
    d=dict()
    for i in str_:
        if(i in d):
            ct=d[i]
            d[i]=ct+1
        else:
            d[i]=1


    count=0
    for k in d:
        if(d[k]==1):
            count+=1
            print(k,end=' ')
    return count,d

print("Count of unique characters are : ",countUnique("hello manmay"))