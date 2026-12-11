import os, sys  # unused imports


def divide(x):
    unused = 1  # unused local variable
    try:
        return 10 / x
    except:  # bare except
        pass


def compare(x):
    if x == x:  # comparison of identical values
        return None
    return x


def loop_forever(items):
    for i in items:
        pass
