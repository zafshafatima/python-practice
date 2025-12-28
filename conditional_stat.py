age = 24

if(age >= 18):
    print("can vote")
    print("can drive")

age = 23
if(True):
    print("can vote")
    print("can drive")



light = "green"

if(light == "red"):
    print("stop")
elif(light == "green"):
    print("go")
elif(light == "yellow"):
    print("look")

print("end of code")

num = 5
if(num > 2):
    print("greater than 2")
if(num > 3):
    print("greater than 3")
if(num > 2):
    print("greater than 2")
elif(num > 3):
    print("greater than 3")


light = "blue"
if(light == "red"):
    print("stop")
elif(light == "green"):
    print("go")
elif(light == "yellow"):
    print("look")
else:
    print("light is broken")

marks = 74
if(marks >= 90):
    grade = "A"
elif(marks >=  80 and marks < 90):
    grade = "B"
elif(marks >= 70 and marks < 80):
    grade = "C"
else:
    grade = "D"

print("grade of the student ->",grade)

marks = int(input("enter student marks:"))
extra="my marks"
if(marks >= 90):
    grade = "A"
    extra="marks > 90"
elif(marks >= 80 and marks < 90):
    grade = "B"
    extra = "marks > 80"
elif(marks >= 70 and marks < 80):
    grade = "C"
    extra = "marks > 70"
else:
    grade = "D"
    extra = "marks less than 70"
print("grade of the student ->",grade)

print(extra)