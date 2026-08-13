#print("hello")

#if 5 > 2:
#print("failed",99);print("tesr");print(5+3)

# x=int(9)
# X='kk'
# print(type(x),type(X))

# _name,_age ='jack',24
# print(_name+_age)
# print(_age+_name)

#global variable
# x="11"
# def myfunc():
#     x="22"
#     print(x)
# myfunc()
# print(x)

# def  myfunc2():
#     global y
#     y="33"
#     print(y)

# myfunc2()

# a='yy'
# b='zz'
# print(a+b)

#print(bool([]))

# x = 2
# y=5
# print(x**y // (x*y))

#print(15.5%4)

# x = 5
# x |= 3
# print(x)

# x = 5
# x >>= 3
# print(x)

# print(x := 3)
#print(2!=8)

# for x in [1,2,5]:
#     print(x)

# functions
# def greet(name):
#     print ("Hello, "+ name)
# greet("jack")

#lambda functions
# value1 = lambda x: x * 10
# print((value1(5)))

# def profile(name, *lang, **data):
#     print(f"Name: {name}")
#     print(f"Langauges: {lang}")
#     print(f"data: {data}")

# profile("Dane", "English", "German", age =28, country = "SL", phone=  "071")

#classes
# class Person:
#     def __init__(self,name,age = 20):
#         self.name = name
#         self.age = age

#     def __str__(self):
#         return f"name: {self.name}, age: {self.age}"
# p1 = Person("Alice")
# print(p1.name , p1.age)
# print(p1)

#inheritance
# class Person:
#     def __init__(self,name):
#         self.name = name
#     def printName(self):
#         print(self.name)

# class Student(Person):
#     def __init__(self,name):
#         Person.__init__(self,name)
#         #super().__init__(name)

# p1 = Person("Jane")
# p1.printName()
# s1= Student("Alice")
# s1.printName()


#virtual environment
# import cowsay
# cowsay.cow("hello")

#file handling
# with open("read.txt", "r", encoding ="utf-8") as file:
#     for line in file:
#         print(line.strip())

# with open("output.txt", "w", encoding ="utf-8") as file:
#     file.write("test 888")
#     file.write("\n test 777")
