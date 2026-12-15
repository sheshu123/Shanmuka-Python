# print('Secure connection has been established to bank server')
# try:
#     p=int(input('Enter your principal amount  :  '))
#     t=int(input('Enter the duration : '))
#     r=10
#     si=(p*t*r)/100
#     print('simple interest=',si)
# except:
#    print('Please provide a numerical value')

# print('Secure connection has been closed to bank server')


#Else block is used to execute a block of code if no exception occurs in the try block. It is optional and can be used after the except block. The else block will only run if the try block does not raise an exception.

# print('Secure connection has been established to bank server')
# try:
#     p=int(input('Enter your principal amount  :  '))
#     t=int(input('Enter the duration : '))
#     r=10
# except:
#    print('Please provide a numerical value')
# else:
#     si=(p*t*r)/100
#     print('simple interest=',si)
# print('Secure connection has been closed to bank server')

# TYPES OF EXCEPTIONS

# print("Execution started normally")

# List = [10, 20, 0, 40, 50]

# d = {1: 'C', 2: 'Java', 3: 'Python', 4: 'C++'}

# try:
#     r = int(input("Enter the rank of the language: "))
#     print(d[r])

#     num = int(input("Enter the index of numerator: "))
#     den = int(input("Enter the index of denominator: "))

#     print(List[num] / List[den])

# except KeyError:
#     print("Key does not exist")

# except IndexError:
#     print("Index out of bounds")

# except ZeroDivisionError:
#     print("Division by zero")

# except:
#     print("Hey some issue occurred")

# print("Execution terminated normally")


#Only 8 digits : raise ValueError:

def validate_phone_number(mobile_number):
    if len(mobile_number) ==10:
        print("Valid phone number")
    else:
        raise ValueError


#finally keyword

def fun(x):
    try:
        res=100/x
        print('inside try block')
    except:
        print('inside except block')
    else:
        print('inside else block')
    finally:
        print('inside finally block')
def main():
    x=int(input('Enter x : '))
    fun(x)
main()


        

