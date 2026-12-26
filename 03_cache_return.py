from time_utils import deb_timer


def cache_return(func):
    cached = {}

    def wrapper(*args):
        if args in cached:
            print("cached res ")
            return cached[args]
        result = func(*args)
        cached[args] = result
        return result
    return wrapper


@deb_timer
@cache_return
def sum(arg1,arg2):
    return arg1+arg2



x=int(input("first arg :"))
y=int(input("second arg :"))

print("result",sum(x,y))
print("result",sum(x,y))




