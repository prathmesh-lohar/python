import time

def deb_timer(func):
    def wrapper(*args, **kwargs):   #args unliited args and **kwargs is key value args 
        start = time.time()       
        result = func(*args, **kwargs) 
        end = time.time()
        print(f"{func.__name__} ran in {end-start} time")
        return result
    return wrapper


# @deb_timer
# def sleeper(n):
#     time.sleep(n)
# sleeper(2)