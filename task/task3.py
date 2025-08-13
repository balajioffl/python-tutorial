
# 1. range 


for i in range(5):
    print(i)
    
for i in 'hello':
    print(i)
    
for i in range(0,2):
    print(i)

for i in range(0,5):
    print(i,end='')
    
# inclusive range

n=int(input('Enter a number -> '))

for i in range(1,n+1):
    print(i)


# range ( start . stop , step)

for i in range(1,20,3):
    print(i)


# print even numbers between 1 to 20

for i in range(2,21,2):
    print(i)


# negative range 

for i in range(20,1,-5):
    print(i)

# float 

for i in range(3.4):
    print(i)

# 2. repr

n = repr(30)
print(type(n))

s = 'hello\nworld'
print(s)
print(repr(s))

l = [1,2,3,4,5]
print(type(l))
l = repr(l)
print(type(l))
print(l)

s = {3,4,5}
print(type(s))
s = repr(s)
print(type(s))
print(s)

# 3. Reversed

s = ['hello','hii']
r = reversed(s)
print(list(r))

s = (1,2,3,4)
r = reversed(s)
print(tuple(r))

s = 'welcome to vs code'
for i in reversed(s):
    print(i,end='')


# 4. round 

a = 3.2
print(round(a))

b = 3.7
print(round(b))

c = 7.5
print(round(c))

d = 6.5
print(round(d))

e = 34.55434
print(round(e,2))
print(round(e,4))

a = -3.2
print(round(a))

b = -3.7
print(round(b))

c = -7.5
print(round(c))

d = -6.5
print(round(d))

e = -34.55434
print(round(e,2))
print(round(e,4))


# 5. set

s = [1,2,46,'apple','orange']
print(s)
print(set(s))

a = set()
print(a)  
print(type(a))

t = (1, 2, 3, 4, 2, 3, 5)
print(t)
print(set(t))

a = set(range(1,10))
print(a)

d = {'a': 1, 'b': 2, 'c': 3}
print(set(d.keys()))

d = {'a': 1, 'b': 2, 'c': 3}
print(set(d.values()))

d = {'a': 1, 'b': 2, 'c': 3}
print(set(d.items()))

