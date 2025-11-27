# * Takes marks of 5 subjects as input from the user.
# * Stores them in a list.
# Calculates and prints:
# * Total marks
# * Average marks
# * Highest and lowest marks

# * If the average is greater than 90, print "Excellent!"
# * If between 60 and 90, print "Good", otherwise print "Needs Improvement"
# print("Students Marks Analyser")
# marks = []
# for i in range(5):
#     sub_mark = int(input(f"Enter your subject{i+1} marks:"))
#     marks.append(sub_mark)
   
# total_marks=sum(marks)
# print(total_marks)
# avg_marks =total_marks/len(marks)
# print(avg_marks)
# print("Highest marks :", max(marks))
# print("Lowest marks:", min(marks))
# if avg_marks >90:
#     print("excellent")
# elif 60 <=avg_marks <=90:
#     print("Good")
# else:
#     print("Needs Improvement")

# Question: Login System
# Create a dictionary of usernames and passwords:
# users = {"sara": "1234", "john": "abcd", "emma": "pass"}

# Write a loop that allows a user to log in:
# * Ask for username and password.
# * If correct → print "Login successful!" and break.
# * If incorrect → print "Try again!".
# * After 3 failed attempts, print "Access Denied!" and stop the loop.

users = {"sara": "1234", "john": "abcd", "emma": "pass"}
attemps =0
while attempts > 3:
    username = input("enter your username:")
    password = input("enter your password:")
    if username in users and users[username] == password:
        print("Loginsuccesfull")
        break
    else:
        print("try again")
        attempts +=1
if attempts ==3:
    print("Access Denied")
        
      

   

# username ="admin"
# password="admin123"
# attempts= 3
# while attempts>0:
#     user_name =input("enter your username").strip()
#     pass_word = input("enter your password").strip()
#     if username==user_name and password==pass_word:
#         print("Login Successful")
#         break
#     else:
#         print("Tryagain")
#         attempts-=1
# if attempts==0:
#     print("Access denied")

# Question: Even-Odd Separator
# * Write a program that takes 10 integers from the user.
# * Store even numbers in one list and odd numbers in another list.
# * If the user enters a negative number, skip (continue) that number.
# * Finally, print both lists.



# *Question: Word Frequency Counter*
# Ask the user to enter a sentence.
# Count how many times each word appears using a dictionary.
# Ignore case (treat “The” and “the” as same).
# If a word appears more than once, print it as "Repeated word: <word>".

# print("World Frequency")
# sentence= input("enter a sentence")
# print(sentence)
# words =sentence.lower().split()
# print(words)
# word_count = {}
# for w in words:
#     if w in word_count:
#         word_count[w]+=1
#     else:
#         word_count[w]=1
# print(f"word count{word_count}")

# #destructuring
# for w,c in word_count.items():
#     if c>1:
#         print("Repeated word", w)


# Question: Unique Number Finder
# Ask the user to enter 7 numbers.
# Store them in a set (to remove duplicates automatically).
# Then:
# Print all unique numbers.
# If there are less than 7 unique numbers, print how many duplicates were found.
# unique_number = set()
# for i in range(7):
#    number =int(input(f"Enter the {i+1} values :"))
#    unique_number.add(number)

# print(unique_number)

# duplicate = 7 - len(unique_number)
# if duplicate > 0:
#     print(f"Duplicates were found {duplicate}")







