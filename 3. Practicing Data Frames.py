import pandas as pd

orders = {
    'OrderID': [101, 102, 103, 104, 105, 106, 107, 108],
    'Name': ['Aman', 'Sara', 'Ravi', 'Neha', 'Karan', 'Isha', 'Vikram', 'Pooja'],
    'Category': ['Electronics', 'Clothing', 'Electronics', 'Books', 'Electronics', 'Clothing', 'Books', 'Electronics'],
    'Price': [2000, 800, 1500, 400, 2500, 1200, 600, 1800]
}

dfOrders = pd.DataFrame(orders)

print(dfOrders)

print('-' * 100)

# 1. Print all rows where Price > 1000
print('Rows where Price > 1000:')
print(dfOrders[dfOrders['Price'] > 1000])

print('-' * 100)

# 2. All rows belonging to Electronics
print('Rows belonging to Electronics:')
print(dfOrders[dfOrders['Category'] == 'Electronics'])

print('-' * 100)

# 3. Rows belonging to Electronics and Price > 1500
print('Electronics with Price > 1500:')
print(dfOrders[(dfOrders['Category'] == 'Electronics') & (dfOrders['Price'] > 1500)])