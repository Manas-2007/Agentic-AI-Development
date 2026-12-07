# *args takes any number of positional arguments in the functions : IT RETURNS A TUPLE (DATA IN TUPLE DATA STRUCTURE)
def Test(*args):
    print(args)

def Print_args(*args):
    for i in args:
        print(i,end=" ")


Test()
Test(12)
Test(12,14,26,456,4,"M")

Print_args(100,200,300,400,500)

# **kwargs takes any number of keyword arguments in the functions (mainly in the key-value pairs : Dictionary Data Structure)
def Test2(**kwargs):
    print("\n",kwargs)



Test2()
Test2(name="Rahul",marks=89)
