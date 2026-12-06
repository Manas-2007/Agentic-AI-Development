def show_nums():
    yield 10
    yield 20
    yield 30
    yield 40
    yield 50

generator_var=show_nums()

print("Type of Generator :",type(generator_var))
print(next(generator_var))
print(next(generator_var))
print(next(generator_var))
print(next(generator_var))

