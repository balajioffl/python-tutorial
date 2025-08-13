
# users

users = [
    {"id": 1, "name": "Alice", "age": 25, "active": True},
    {"id": 2, "name": "Bob", "age": 30, "active": False},
    {"id": 3, "name": "Charlie", "age": 22, "active": True},
    {"id": 4, "name": "David", "age": 28, "active": True},
    {"id": 5, "name": "Eva", "age": 26, "active": False},
    {"id": 6, "name": "Frank", "age": 33, "active": True},
    {"id": 7, "name": "Grace", "age": 24, "active": True},
    {"id": 8, "name": "Hannah", "age": 27, "active": False},
    {"id": 9, "name": "Ian", "age": 35, "active": True},
    {"id": 10, "name": "Jane", "age": 29, "active": True},
    {"id": 11, "name": "Kyle", "age": 23, "active": False},
    {"id": 12, "name": "Lily", "age": 31, "active": True},
    {"id": 13, "name": "Mike", "age": 21, "active": False},
    {"id": 14, "name": "Nina", "age": 32, "active": True},
    {"id": 15, "name": "Oscar", "age": 20, "active": False},
    {"id": 16, "name": "Paul", "age": 36, "active": True},
    {"id": 17, "name": "Quinn", "age": 22, "active": False},
    {"id": 18, "name": "Rachel", "age": 28, "active": True},
    {"id": 19, "name": "Steve", "age": 27, "active": True},
    {"id": 20, "name": "Tina", "age": 34, "active": False}
]

# products

products = [
    {"id": 1, "name": "Laptop", "price": 70000.0, "category": "Electronics"},
    {"id": 2, "name": "Smartphone", "price": 40000.0, "category": "Electronics"},
    {"id": 3, "name": "Shoes", "price": 3000.0, "category": "Fashion"},
    {"id": 4, "name": "Backpack", "price": 1500.0, "category": "Fashion"},
    {"id": 5, "name": "Keyboard", "price": 1200.0, "category": "Electronics"},
    {"id": 6, "name": "Watch", "price": 3500.0, "category": "Fashion"},
    {"id": 7, "name": "Book", "price": 500.0, "category": "Books"},
    {"id": 8, "name": "Monitor", "price": 9000.0, "category": "Electronics"},
    {"id": 9, "name": "Pen", "price": 50.0, "category": "Stationery"},
    {"id": 10, "name": "Notebook", "price": 100.0, "category": "Stationery"},
    {"id": 11, "name": "Tablet", "price": 25000.0, "category": "Electronics"},
    {"id": 12, "name": "Printer", "price": 8500.0, "category": "Electronics"},
    {"id": 13, "name": "Jeans", "price": 2200.0, "category": "Fashion"},
    {"id": 14, "name": "T-shirt", "price": 800.0, "category": "Fashion"},
    {"id": 15, "name": "Desk", "price": 5000.0, "category": "Furniture"},
    {"id": 16, "name": "Chair", "price": 3000.0, "category": "Furniture"},
    {"id": 17, "name": "Lamp", "price": 1200.0, "category": "Furniture"},
    {"id": 18, "name": "Router", "price": 2300.0, "category": "Electronics"},
    {"id": 19, "name": "Headphones", "price": 2500.0, "category": "Electronics"},
    {"id": 20, "name": "Charger", "price": 1500.0, "category": "Electronics"}
]


# 1. if
    # Print all user names who are active and under 30 years old.

for user in users:
    if user['active'] == True and user['age'] < 30:
        print(user['name'])
        
        
# 2. nested if
    # For each product, check
    # If category is "Electronics", then
    # If price is above ₹10,000, print product name and price.

for product in products:
    if product['category'] == 'Electronics':
        if product['price'] > 10000:
            print(product['name'],product['price'])
    

# 3. match (Python 3.10+)
    # Use match to categorize products by their category:
    # "Electronics" → "Tech"
    # "Books" or "Stationery" → "Study"
    # "Fashion" → "Style"
    # All others → "Misc"
    # Print product name and its new category group.

for product in products:
    product_category = product['category']
    match product_category:
        case 'Electronics':
            product['category'] = 'Tech'
        case 'Books' | 'Stationery':
            product['category'] = 'Study'
        case 'Fashion':
            product['category'] = 'Style'
        case _:
            product['category'] = 'Misc'
    print(product['name'],product['category'])
    

# 4. for
    # Loop through users and print names of all users whose age is between 25 and 30 (inclusive).
    
for user in users:
    if user["age"] in range(25,31):
        print(user["name"])


# 5.  for else
    # Search for a product named "Smartphone".
    # If found, print "Smartphone is available".
    # If not, print "Smartphone not found".
    
for product in products:
    if product["name"] == "Smartphone":
        print("Smartphone is available")
        break
else:
    print("Smartphone not found")


# 6. while
    # Print the first 5 product names using a while loop.
    
i = 0
while i < 5:
    print(products[i]["name"])
    i = i + 1


# 7.  break
    # Loop through products. Print names until a product with price below ₹1000 is found, then stop.

for product in products:
    if product['price'] < 1000:
        break
    else:
        print(product['name'])


# 8 . Continue
    # Loop through users and skip printing names of inactive users using continue.
    
for user in users:
    if user['active'] == False:
        continue
    else:
        print(user['name'],user['active'])


# 9.  pass
    # Loop through the product list. Use pass for products under ₹2000. For others, print "Featured: <Product Name>".

for product in products:
    if product['price'] < 2000:
        pass
    else:
        print("Featured: ",product['name'],product['price'])


# 10. for else - match
    # Use match to check age group:
    # <25: "Young"
    # >=25 and <35: "Adult"
    # >=35: "Senior"
    # If no user is in "Young" category, use else to print: "No young users found"

for user in users:
    age = user["age"]
    young = False
    match age:
        case age if age < 25:
            young = True
            print("Young")
        case age if 25 >= age < 35:
            print("Adult")
        case age if age >= 35:
            print("Senior")
else:
    if young == False:
        print("No young users found")