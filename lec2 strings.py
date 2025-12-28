str1 = "This is a string."
str2 = 'This is a string'
str3 = """This is a string"""

"this is apnacollege's tutorial."

str4 = "This is a string. we are creating it in python."

str5 = ("This is a string.\n we are creating it in python.")
print(str5)

str6 = "This is a string.\t we are creating it in python."
print(str6)

str7 = "Afsha"
str8 = "Fatima"
print(str7+str8)

str7 = "Afsha"
str8 = "Fatima"
final_str = str7+str8
print(final_str)


str9 = "Afsha"
len1 = len(str9)
print(len1)

str10 = "Fatima"
len2 = len(str10)
print(len2)

final_str = str9 + " " + str10
print(final_str)
print(len(final_str))


str = "Afsha"
ch = str[1]
print(ch)

str = "Fatima"
ch = str[0]
print(ch)

str = "Afsha Fatima"
ch = str[5]
print(ch)

str = "Afsha Fatim"
ch = str[6]
print(ch)

str = "Afsha Fatima"
print(str[1:4])

str = "Afsha Fatima"
print(str[0:5])

str = "Afsha Fatima Zaidi"
print(str[5:len(str)])

str = "Afsha Fatima Zaidi"
print(str[5:])

str = "Apple"
print(str[-5:-2])


str = "I am studying python from ApnaCollege"
print(str.endswith("ege"))

str = "I am studying python from ApnaCollege"
print(str.endswith("ge"))

str = "I am studying python from ApnaCollege"
print(str.endswith("app"))

str = "i am studying python from ApnaCollege"
print(str.capitalize())

str = "i am studying python from ApnaCollege"
print(str.capitalize())
print(str)

str = "i am studying python from ApnaCollege"
str =str.capitalize()
print(str)

str = "i am studying python from ApnaCollege"
print(str.replace("o","a"))

str = "i am studying python from ApnaCollege"
print(str.replace("python","javascript"))

str = "I am from Mahasamund."
print(str.find("Mahasamund"))

str = "My name is Afsha."
print(str.find("Afsha"))

str = "My name is Afsha."
print(str.find("q"))

str = "I am studying from python from Apnacollege."
print(str.count("from"))
str = "I am studying from python from ApnaCollege."
print(str.count("i"))

name =input("Enter your name: ")
print("length of your name is",len(name))



