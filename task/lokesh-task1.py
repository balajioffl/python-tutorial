
# 1 . Number Pattern Generator

n = int(input("enter a number -> "))

for i in range(1,n+1):
    print()
    for j in range(1,i+1):
        print(j,end=' ')


# 2.Pyramid Star Pattern

n = int(input('enter a number -> '))

for i in range(1,n+1):
    print(" "*(n-i),"* "*i)

# 3. swapcase

string = 'HelloWORLd'
new = ''

for s in string:
    if s.isupper():
       new +=  s.lower()
    else:
       new +=  s.upper()
print(new)


# 4. union list

a = [1,2,3,3]
b = [4,5,6]

a.extend(b)
r = []

for i in a:
    if i not in r:
        r.append(i)   
print(r)
    
       
# 5. Largest & Smallest in a List

arr = [2,1,3,5,4]
largest = arr[0]
smallest = arr[0]

for i in arr:
    if i > largest:
        largest = i
    elif i < smallest:
        smallest = i
print(f'smallest : {smallest},largest : {largest}')


# 6.Remove Duplicates from a List

l = [1,2,3,4,4,3,2,1]
res = []
for i in l:
    if i not in res:
        res.append(i)
print(res)


# 7.Second Largest Number in a List

arr = [5,1,2,4,5,6]
largest = arr[0]
second = arr[0]

for i in arr:
    if i > largest:
        largest = i
for j in arr:
    if j > second and j < largest:
        second = i
print(second)



