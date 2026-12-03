# Versión original (sin refactorizar)
def f(t, a, b=0):
    if t == "c":
        r = 3.14 * a * a
        print("area", r)
    elif t == "r":
        r = a * b
        print("area", r)
    elif t == "t":
        r = a * b / 2
        print("area", r)
    else:
        print("error")


f("c", 5)
f("r", 4, 6)
f("t", 3, 8)
