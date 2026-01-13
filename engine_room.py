str= "Hello WOrld, Welcome to python programming"
num1=34
num2=44
num3=2.3
num4=0.5

demo = "Hello Python"
num = 303
print(num)
print(demo)

print('----------------------------')

print(type(num))
print(type(demo))
print('----------------------------')

print(demo[0])
print(demo[-1])
print(demo[2:8])
print(demo[:])

print('----------------------------')

text ="HELlo, WelCOme DeAR CusTOmer"

# upper case
print(text.upper())

# lower case
print(text.lower())

# onlt title remains captial
print(text.title())

print('----------------------------')
# check the number of times a character is present in string
print(text.count('L'))

print('----------------------------')
# to check the index of a character

#str= "hello world"
print(str.find('d'))
print(str.find('z')) # gives -1 --> meaning that the character 'z' does NOT exist

print('----------------------------')
# to replace the word/words
sent="Hello dear user to using python."
print(sent)
print(sent.replace('Hello','Welcome'))

print('----------------------------')
# strip() --> to Remove blank spaces
dem="      PYTHON    "
print(dem)
print(dem.strip())  # strip( removes blank spaces)

print('----------------------------')
# checking the length of the string

print(len(dem))
print(len(dem.strip()))

# another way to check if blanks spaces are removed using the count()

print(dem.count(' '))
print(dem.strip().count(' '))

print('----------------------------')
#split() --> can be used to split the character into a list
#IMP CONCEPT
msg="Hello this is python programming"
print(msg)
print(msg.split())

print('----------------------------')
name= '{} {}'.format('first','last')
print(name)
print('My name is {} and her name is {}'.format('Vedashri','Vss'))

print('----------------------------')
print(f'The type of num1 is : {type(num1)}')
print(f'The type of num1 is : {type(num2)}')
print(f'The type of num1 is : {type(num3)}')
print(f'The type of num1 is : {type(num4)}')

print('----------------------------')
#type casting
new_num=int(num4)
print(f'New type of num4 is {type(new_num)}')

print('----------------------------')
print(f'num1={num1},\nnum2={num2},\nnum3={num3},\nnum4={num4}')

#performing operations using operators
print(num1+num2)
print(num3-num4)
print(num1*num3)

print(num1>num2)
print(num1 <num2 and num3 > num4)
print(5**2)
print(5==5)
print (7 != 7)

num=2
num +=5
print(f'num(2) + 5 = {num}')

print('------------------------------------------------')
#if-elif-else loop
age=int(input("Enter your age: "))
if (age<0 and age<18):
    print("Not eligible")
elif(age>= 18):
    print("Eligible voter")
else:
    print("Invalid input age")

print('------------------------------------------------')
 # list and for loop
list=['Apple','Orange']
print(list)
for x in list:
    print(x)

print('------------------------------------------------')
# function

def add(a,b):
    sum=a+b
    return sum
print(add(34,56))

print('------------------------------------------------')
print('Portfolio activity')

dict={
    "Name": "Vedashri",
    "Age": 20,
    "Skills" : ['Python','AIML Basics','C++']
}
print(type(dict))
print(dict)
for items in dict:
    print(items,dict[items])
    if(items == "Skills"):
        print(f'\nSkills are : {dict["Skills"]}')

