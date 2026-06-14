import time

def factorial(num):
    if num == 1:
        return 1
    return num * factorial(num - 1)

print(factorial(5))

def countdown(num):
    if num == 0:
        print("countdown Finished")
        return
    print(num)
    #time.sleep(1)
    countdown(num-1)
countdown(10)

def fibbonaci(num):
    if num == 0  or num == 1:
        return num
    else:
        return fibbonaci(num - 1) + fibbonaci(num - 2)
print(fibbonaci(6))