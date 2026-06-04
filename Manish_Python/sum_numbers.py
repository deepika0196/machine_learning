def findSum(n):
    if n ==1:
        return 1
    return n + findSum(n-1)

n=int(input("Enter the number "))
result =findSum(n)
print(result)

# use of formula n*(n +1)/2