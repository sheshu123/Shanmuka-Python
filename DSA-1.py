# #Square problem

# n=5
# for i in range(n):
#     for j in range(n):
#         print("*",end="")
#     print()


# #Right angle triangle

# n=5
# for i in range(1,6):
#     print("*"*i)

# #Invertible triangle

# n=10
# for i in range(n,0,-1):
#     print("*"*i)

#Full Pyramid

# n=8
# for i in range(1,n):
#     print(" "*(n-i)+"* "*i)

#Inverted Pyramid

# n=8
# for i in range(n,0,-1):
#     print(" "*(n-i)+"* "*i)

#Diamond pattern

# n=8
# for i in range(1,n):
#     print(" "*(n-i)+"* "*i)
# for i in range(n,0,-1):
#     print(" "*(n-i)+"* "*i)


#Holo square

n=5
for i in range(n):
    for j in range(n):
        if (i==0 or i==n-1 or j==0 or j==n-1):
             print("  *", end="")
        else:    
             print("   ", end="")
    print()

