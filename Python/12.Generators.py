def FunctionTest():
    print("This is first yield test....")
    yield 10

    print("This is second yield test....")
    yield 20

    print("This is third yield test.....")
    yield 30


result_test = FunctionTest()

print("Type of Data :",type(result_test))

print("------1st Calling-----")
print(next(result_test))

print("-----2nd calling------")
print(next(result_test))

print("-----3rd Calling------")
print(next(result_test))

print("-----4th calling (out of source)-----")
print(next(result_test))