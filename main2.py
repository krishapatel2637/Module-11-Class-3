def number(n):
    if n<0:
        return
    print(n)
    n =  n - 1
    number(n)
number(10)