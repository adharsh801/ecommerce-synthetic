import csv
import random
from datetime import datetime, timedelta

# Set random seed for reproducibility
random.seed(42)

# Generate customers
customers = []
countries = ['USA', 'Canada', 'UK', 'Germany', 'France', 'Australia', 'Japan', 'Brazil', 'India', 'Mexico']
first_names = ['John', 'Jane', 'Michael', 'Sarah', 'David', 'Emily', 'Robert', 'Jessica', 'William', 'Amanda',
               'James', 'Lisa', 'Richard', 'Michelle', 'Joseph', 'Kimberly', 'Thomas', 'Ashley', 'Christopher', 'Amy']
last_names = ['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller', 'Davis', 'Rodriguez', 'Martinez',
              'Hernandez', 'Lopez', 'Wilson', 'Anderson', 'Thomas', 'Taylor', 'Moore', 'Jackson', 'Martin', 'Lee']

for i in range(1, 11):
    first = random.choice(first_names)
    last = random.choice(last_names)
    customers.append({
        'customer_id': i,
        'name': f'{first} {last}',
        'email': f'{first.lower()}.{last.lower()}@example.com',
        'signup_date': (datetime(2023, 1, 1) + timedelta(days=random.randint(0, 365))).strftime('%Y-%m-%d'),
        'country': random.choice(countries)
    })

# Generate products
products = []
categories = ['Electronics', 'Clothing', 'Home & Garden', 'Books', 'Sports', 'Toys', 'Beauty', 'Food']
product_names = {
    'Electronics': ['Smartphone', 'Laptop', 'Tablet', 'Headphones', 'Smart Watch'],
    'Clothing': ['T-Shirt', 'Jeans', 'Jacket', 'Sneakers', 'Dress'],
    'Home & Garden': ['Coffee Maker', 'Vacuum Cleaner', 'Lamp', 'Plant Pot', 'Tool Set'],
    'Books': ['Novel', 'Cookbook', 'Biography', 'Textbook', 'Comic Book'],
    'Sports': ['Basketball', 'Yoga Mat', 'Dumbbells', 'Running Shoes', 'Bicycle'],
    'Toys': ['Action Figure', 'Board Game', 'Puzzle', 'Doll', 'Building Blocks'],
    'Beauty': ['Face Cream', 'Shampoo', 'Lipstick', 'Perfume', 'Sunscreen'],
    'Food': ['Chocolate Bar', 'Coffee Beans', 'Olive Oil', 'Honey', 'Tea']
}

product_id = 1
for category in categories:
    for name in product_names[category][:2]:  # 2 products per category = 16, we'll use 15
        if product_id <= 15:
            products.append({
                'product_id': product_id,
                'name': f'{name}',
                'category': category,
                'price': round(random.uniform(10.0, 500.0), 2),
                'stock_qty': random.randint(0, 100)
            })
            product_id += 1

# Generate orders
orders = []
statuses = ['pending', 'processing', 'shipped', 'delivered', 'cancelled']
start_date = datetime(2024, 1, 1)
end_date = datetime(2024, 12, 31)

for i in range(1, 21):
    orders.append({
        'order_id': i,
        'customer_id': random.randint(1, 10),
        'order_date': (start_date + timedelta(days=random.randint(0, (end_date - start_date).days))).strftime('%Y-%m-%d'),
        'status': random.choice(statuses)
    })

# Generate order_items
order_items = []
order_item_id = 1
for order in orders:
    num_items = random.randint(1, 4)  # 1-4 items per order
    for _ in range(num_items):
        product = random.choice(products)
        order_items.append({
            'order_item_id': order_item_id,
            'order_id': order['order_id'],
            'product_id': product['product_id'],
            'quantity': random.randint(1, 5),
            'unit_price': product['price']
        })
        order_item_id += 1

# Generate payments
payments = []
payment_methods = ['credit_card', 'debit_card', 'paypal', 'bank_transfer', 'cash_on_delivery']
payment_statuses = ['completed', 'pending', 'failed', 'refunded']

for order in orders:
    # Calculate total amount from order_items
    order_total = sum(item['unit_price'] * item['quantity'] 
                     for item in order_items 
                     if item['order_id'] == order['order_id'])
    
    order_date = datetime.strptime(order['order_date'], '%Y-%m-%d')
    payment_date = order_date + timedelta(days=random.randint(0, 3))
    
    payments.append({
        'payment_id': order['order_id'],
        'order_id': order['order_id'],
        'amount': round(order_total, 2),
        'payment_date': payment_date.strftime('%Y-%m-%d'),
        'method': random.choice(payment_methods),
        'status': random.choice(payment_statuses)
    })

# Write to CSV files
files_data = [
    ('customers.csv', ['customer_id', 'name', 'email', 'signup_date', 'country'], customers),
    ('products.csv', ['product_id', 'name', 'category', 'price', 'stock_qty'], products),
    ('orders.csv', ['order_id', 'customer_id', 'order_date', 'status'], orders),
    ('order_items.csv', ['order_item_id', 'order_id', 'product_id', 'quantity', 'unit_price'], order_items),
    ('payments.csv', ['payment_id', 'order_id', 'amount', 'payment_date', 'method', 'status'], payments)
]

for filename, fieldnames, data in files_data:
    with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)
    
    # Print first 5 rows
    print(f'\n{filename} (first 5 rows):')
    print('-' * 80)
    with open(filename, 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        for i, row in enumerate(reader):
            if i < 6:  # Header + 5 rows
                print(', '.join(row))
            else:
                break
    print(f'Total rows: {len(data)}')

