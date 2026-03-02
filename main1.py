a = [10, 20, 4, 5, 7, 40]
def sumoflist(a):
    if(len(a)==0):
        return 0
    return a[0] + sumoflist(a[1:])
result = sumoflist(a)
print(f"The sum of list is {result}.")