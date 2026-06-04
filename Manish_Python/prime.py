# print("The list of prime number from 1 to 100")
# for n in range(1,11):
#     if n>1:
#         for i in range(2,n):
#             if n%i==0:
#                 break
#         else:
#             print(n)

######to increase the efficiency - traverse till the square root of n 

def is_prime_number(limit):
    for n in range(2,limit+1):
        is_prime = True
        for i in range(2, int(n**0.5)+1):
            if n%i==0:
                is_prime=False
                break
        if is_prime:
            print(n)

is_prime_number(100)
