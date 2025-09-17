def foo(x):
    print("x: " , x)
    print("id(x): " , id(x))
    print()
    x[0] = ['def']
    x[1] = ['abc']
    print("x: " , x)
    print()
    return id(x)

print()

q = ['abc' , 'def']  # q is a list, therefore mutable

print("q: " , q)

print("id(q): " , id(q))

print()

a = foo(q)

print("foo(q): " , a)

print("id(q) == foo(q): " , id(q) == a) # True because q is mutable

print()

print("q: " , q)

print()
# print(min(max(False , -3 , -4) , 2 , 7))