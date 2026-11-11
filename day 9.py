#CONCATENATION OF LISTS

# list1=[10,20,30]

# list2=[40,50,60]

# list3=list1+list2

# print(list3)


#REPLICATION OF LISTS

# list=[0]*10

# print(list)

# list1=[1,2,3]*5

# print(list1)

#TO FIND MAXIMUM VALUE

# profits=[200,450,300]
# max_profit=profits[0]
# for p in profits:
#     if p>max_profit:
#         max_profit=p
# else:
#     print("Heighest profit :",max_profit)




# a="shanMuka $% !!!!!! shanMuka"
# print(len(a))
# print(a.lower())
# print(a.upper())
# print(a.rstrip("!"))
# print(a.lstrip("sha"))
# print(a.replace("shan","kalyan"))
# print(a.split(" "))
# print(a.capitalize())
# print(a.center(50,' '))
# print(a.count("shanMuka"))
# print(a.endswith("shanMuka"))
# print(a.find("shanMuka"))
# print(a.index("shanMuka"))
# print(a.isalnum())
# print(a.isalpha())
# print(a.isdigit())
# print(a.islower())
# print(a.isupper())
# print(a.isspace())
# print(a.title())
# print(a.startswith("shanMuka"))
# print(a.swapcase())
# print(a.istitle())


#TIME 

# import time
# Timestamp=time.strftime('%H')
# print(Timestamp)
# timestamp=int(input("Enter the time in 24 hour format: "))
# if timestamp>12:
#     print("Good Afternoon")
# elif timestamp>18:
#     print("Good Evening")
# elif timestamp>21: 
#     print("Good Night")
# else:
#     print("Good Morning")

#Match case statement

# x=int(input("Enter the number: "))
# match x:
#     case 0:
#         print("Zero")
#     case 1:
#         print("One")
#     case 2:
#         print("Two")
#     case 3:
#         print("Three")
#     case _:
#         print("Number not in range")