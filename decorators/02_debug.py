
def debug(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        args_val = ', '.join(str(arg) for arg in args)
        kwargs_val =', '.join(f"{k}={v}" for k,v in kwargs.items())
        print(f"name of fuc: {func.__name__} and argument values {args_val} , {kwargs_val}")
        return result
    return wrapper

@debug
def test(val1, val2):
    res = val1 * val2
    return res

print(test(44,55))


@debug
def gret(name, gereting = "hello"):
    print(f"{gereting}, {name}")


gret("prathmesh", gereting="hi")