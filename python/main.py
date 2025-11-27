# a= "Aparna"
# b= "Nagercoil"
# print("Hi, My name is", a ,",","I am from", b)
# # format string
# print(f"hi my name is {a},I am from {b}. ")

# # type of the variable
# print(type(a))

# # #userinput and type conversion
# name =bool(input("Enter your name:"))
# print(name)

# Age =int(input("Enter your age:"))
# print("Your Age next year will be", Age+1)

# # #data types
# h = 840 #int
# w= 600
# img_size= 157.1 
# img_name = "panda.webp"
# is_png = False
# print(f"height:{h},width: {w} , size: {img_size}, name:{img_name}, png:{is_png}")

# """operator
# 1. Arithmatic Operators :+,-,*,/, //, %
# 2. comparison Operators: == , != , > ,>=, <= """

# Image = h * w > 10000
# print( "Is image large? :", Image)

# Height = int(input("Enter Height:"))
# Width = int(input("Enter Width:"))
# if(Width > Height):
#     print("Landscape")
# elif( Width < Height):
#     print("Potrait")
# else:
#     print("This is not a image")

# #Ternary Operator
# pixel_value = 170
# Result ="dark" if pixel_value <85 else "Bright"
# print(Result)


#Day2

# Language = input("enter your favourite language:")
# print(len(Language))

# #datastructures
# #list
# values = [230, 425, 213, 321,30]
# print("Maximum Values:", max(values))
# print("Minimum values :",min(values))
# print(values[1])
# values.append(43)
# print(values)

# # Tuple
# image_size=(1234,456)
# #destructuring
# w,h=image_size
# print(w)

# #set
# Fruits = {"apple", "banana","apple","orange"}
# print(Fruits)

# # #Dictionaries
# image_info = {
#     "img_name": "panda.webp",
#     "resolution": (840, 600),
#     "channels": 3,
#     "labels":["panda","animal","zoo"],
#     "details":{"name":"panda","city":"nagercoil"}
# }
# print(image_info.get("img_name"))
# print(image_info["labels"][1])
# print(image_info["details"]["city"])
# print(image_info.keys())
# print(image_info.values())
# print(image_info.items())


# pro = "Python programming"
# print(pro[7:10])
# print(pro[2:10:2])
# #reverse
# print(pro[: : -1])

# #ClassstimeExercise
# #list
# values = [100, 200, 250, 300, 350]
# for i in values:
#     if(i > 200):
#         print(i)

# # #tuple
#atore width and height of 3 images using tuples and the total number ofpixels for each
# img1= (1023, 456)
# img2= (1098, 324)
# img3=(1034,600)

# print("Total pixels in image 1 :", img1[0]*img1[1])
# print("Total pixels in image 2 :", img2[0]*img2[1])
# print("Total pixels in image 3:", img3[0]*img3[1])
#create a nested dict of 3 images with their labels and print all file  name with the label car

# pic1 = {
#     "image1":{"filename":"panda.webp","labels":["panda","animal","zoo"]},
#     "image2":{"filename": "car.webp", "labels": ["vehicle", "car","road"]},
#     "image3":{"filename": "parrot.webp", "labels": ["bird", "green","Peek"]},
#     }
# for d,j in pic1.items():
#     if "animal" in j["labels"]:
#         print(j["filename"])


# # Forloop

# for a in ["A","p","a","r","n","a"]:
#     print(a)

# for i in range(1,7):
#     print(i)

# name = "Aparna"
# print(len(name))
# for j in range(len(name)):
#     if j ==4:
#         break
#     if j== 2:
#         continue
#     print(j)

# #whileloop
# while True:
#     response = input("Enter 'q' to quit:" )
#     if response.lower()=="q":
#         print("exiting the loop")
#         break
#     else:
#         print("your response:", response)


# counter =10
# while counter > 0:
#     print(counter)
#     counter-=1

# #function
# def internship():
#     print("I am learning Computer vision internship")

# internship()

# def internships(intern_name):
#     print(f"I am learning {intern_name} internship")

# internships("computer vision")


# def number(a,b):
#     h=10
#     print(h)
#     return a+b

# print(number(5,6))

# def read_image(file):
#     print(f"reading {file}")

# def preprocess_image(f):
#     print(f"preprocessing {f}")

# def detect_edges(files):
#     print(f"detecting edges {files}")

# def main():
#     read_image("panda.webp")
#     preprocess_image("panda.webp")
#     detect_edges("panda.webp")

# main()

# #create a function count_dark_pixels(pixels) that returns how many pixel values are below 100

# def count_dark_pixels(pixels):
#     count =0
#     for pp in  pixels:
#         if pp < 100:
#             count+=1
#     return f"count:{count}"
# # #alter method
# p=[10,50,150,200,300]
# v=count_dark_pixels(p)
# print(v)

# normal method
# print(count_dark_pixels([10,50,150,200,300]))


#File HAndling
#reading the file
#using with open()  is context manager

# with open("data.txt","r") as file:
#     for i in file:
#         print(i.strip())

#     #alter
#     result = file.read()
#     print(result)


# with open("data.txt", "w") as file:
#     # file.write('["panda.webp","cat.jpg","dog.jpg","lion.jpg"]')
#     images = ["panda.webp","cat.jpg","dog.jpg","lion.jpg"]
#     file.write("\n".join(images))

#     for i in images:
#         file.write(i+"\n")


# with  open("data.txt", "a") as file:
#     file.write("bear.jpg \n")

# # # spilt and join
# fruits ="apple"
# # print(fruits.split("p"))
# # print(fruits.split())

# new_fruit=fruits.split("p")
# print("p".join(new_fruit))

# # #error handling
# try:
#     with open("panda.webp", "rb") as file:
#         result = file.read()
#         print(result)
# except FileNotFoundError:
#     print("File not found")


# def check_pixels(pixel):
#     try:
#         if not 0 <= pixel <=255:
#             raise ValueError("pixel values is out of range")
#         print("Valid pixel",pixel)
#     except TypeError as e:
#         print("error:", e)

# check_pixels("300")

#day4
# mulitple exception handling
# try:
#     a= int(input("Enter pixel value:"))
#     b= int(input("Enter pixel value:"))
#     print(a/b)   
# except Exception as e:
#     print("please enter a valid number", e)
# except ZeroDivisionError:
#     print("divide by 0 is not possible")

#Module

# import math
# print(math.sqrt(16))
# print(math.pi)

# import random
# print(random.randint(1,11))
# print(random.random())

#rock paper scissor game under module
# rps=["rock","paper","scissor"]
# computer=random.choice(rps)

# user=input("enter the choice[rock,paper ,scissor]")

# if computer == user :
#     print("Match tie")
# elif user == "scissor" and computer == "paper" or user ==" rock" and computer == "scissor" or user == "paper" and computer == "rock":
#     print("user wins")
# else:
#     print("computer wins")

# import datetime
# now = datetime.datetime.now()
# print(now)
# print(now.year)
# print(now.strftime("%Y-%m-%d %H:%M:%S"))

# import time
# print(time.time())

# #userdefined module

# # from sample import random_number_generation as rng, add as a, mul as m ,name as n
# print(rng())
# print(a(5,20))
# print(m(12,5))
# print(n)


# from sample import *
# print(random_number_generation())
# print(add(5,20))
# print(mul(12,5))
# print(name)

#third party module
import numpy as np #type:ignore

#1D
# a= np.array([10,20,30,40])
# print(a)
# print(type(a))
# print(a.shape)

# #2D
# image = np.array([
#     [10,11,100],
#     [23,45,67],
#     [200,243,253]
# ])
# print(image)
# print(image[1][1])
# print(image.shape)

# img = np.random.randint(0,255, (2,3,3))
# print(img)



var ="2+3"
result =eval(var)
print(result)

import sys
val =sys.path
print(val)