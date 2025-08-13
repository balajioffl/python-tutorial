
# 1. Positional Arguments
# Create a function multiply(x, y) that returns the product of two numbers.
# Call it using positional arguments: multiply(4, 5)

def add(a,b):
    return a * b
print(add(2,3))


# 2. Keyword Arguments
# Create a function bio(name, age, city) and call it using keywords in any order.

def bio(name,age,city):
    print(f"name: {name}, age: {age}, city: {city}")
bio(name='Balaji',age=20,city='Trichy')


# 3. Default Arguments
# Write a function welcome(name, role="Guest") that prints:
# "Welcome <name>, your role is <role>"
# - Call it once with one argument, once with both.

def welcome(name,role='guest'):
    print(f'welcome {name} ! your role is {role}')
welcome('Balaji','Fullstack developer Trainee')
welcome('Balaji')


# 4. Positional-Only Arguments
# Define a function power(base, exponent, /) that returns base ** exponent.
# - Try calling with keywords and note the error.

def power(base,exponent,/):
    return base ** exponent
print(power(2,3))
# print(power(base=2,exponent=3)) error statement


# 5. Keyword-Only Arguments
# Create a function order(item, *, quantity=1)
# - Call it with order("Coffee", quantity=2)
# - Try calling without keyword and observe.

def order(item,*,quantity=1):
    print(f'item : {item} , quantity : {quantity}')
order('coffee',quantity=2)
# order('coffee',2) error statement


# 6. *args (Arbitrary Positional)
# Write a function max_value(*nums) that returns the largest number.
# - Test it with multiple values.

def max_value(*nums):
    return max(nums)
print(max_value(10,2,3,4,5))


# 7. **kwargs (Arbitrary Keyword)
# Write a function settings(**options) that prints all configuration options.
# - Example call: settings(theme="dark", font="Arial")

def settings(**options):
    print(options)
settings(theme="dark", font="Arial",version='Android 15',RAM='12Gb')


# 8. Function with All Type]s
# Create a function with the following signature:
# def config(app, /, *, mode="light", **extras):
# - What type of argument is each?
# - Call it as config("myApp", mode="dark", version="1.0")

def config(app,/,*,mode='light',**extras):
    print(f'Positional Arguments : {app} , Keyword Arguments : {mode} , **kwargs : {extras}')
config("myApp", mode="dark", version="1.0",size='10mb')


# 9. Function Call Output
# What is the output of the following code?
# def test(a, b=5, *args, **kwargs):
# print(a, b, args, kwargs)
# test(1, 2, 3, 4, x=5, y=6)

def test(a, b=5, *args, **kwargs):
    print(a, b, args, kwargs)
test(1, 2, 3, 4, x=5, y=6)
test(1, 1, 2, 3, x=5, y=6)
test(1,4,3,3,3,3,3,c=10,d=20)


# 10. Mixing Everything
# Write a function that:
# - Takes one positional-only parameter
# - Has a default parameter
# - Requires one keyword-only parameter
# - Accepts extra keyword arguments
# Test the function by calling it with a mix of all the types.

def all(name,/,*,age=18,dept,**extras):
    print(f'My name is {name} , I am {age} years old')
    print(f'Studying in {dept} department')
    print(f'Hobbies are {extras}')
all('Balaji', age=20, dept='Computer', hobby1='music', hobby2='cricket', hobby3='travel')


