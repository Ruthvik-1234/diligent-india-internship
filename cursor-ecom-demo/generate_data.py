# generate_data.py
import csv
import random
from datetime import datetime, timedelta
import os

os.makedirs("data", exist_ok=True)

NUM_CUSTOMERS = 25
NUM_PRODUCTS = 30
NUM_ORDERS = 60
NUM_ORDER_ITEMS = 150
NUM_PAYMENTS = NUM_ORDERS

# helper data
cities = ["Bangalore","Delhi","Mumbai","Chennai","Kolkata","Hyderabad","Pune","Ahmedabad"]
categories = ["electronics","clothing","home","sports","books","toys"]

# 1. customers.csv -> id, name, email, phone, city
with open("data/customers.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id","name","email","phone","city"])
    for i in range(1, NUM_CUSTOMERS+1):
        name = f"Customer{i}"
        email = f"customer{i}@example.com"
        phone = f"9{random.randint(10**8, 10**9-1)}"
        city = random.choice(cities)
        w.writerow([i, name, email, phone, city])

# 2. products.csv -> id, name, category, price
with open("data/products.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id","name","category","price"])
    for i in range(1, NUM_PRODUCTS+1):
        name = f"Product{i}"
        category = random.choice(categories)
        price = round(random.uniform(50, 5000), 2)
        w.writerow([i, name, category, price])

# 3. orders.csv -> id, customer_id, order_date
start_date = datetime.now() - timedelta(days=120)
with open("data/orders.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id","customer_id","order_date"])
    for i in range(1, NUM_ORDERS+1):
        customer_id = random.randint(1, NUM_CUSTOMERS)
        dt = start_date + timedelta(days=random.randint(0,120))
        w.writerow([i, customer_id, dt.strftime("%Y-%m-%d")])

# 4. order_items.csv -> id, order_id, product_id, quantity
with open("data/order_items.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id","order_id","product_id","quantity"])
    oid = 1
    for i in range(1, NUM_ORDER_ITEMS+1):
        order_id = random.randint(1, NUM_ORDERS)
        product_id = random.randint(1, NUM_PRODUCTS)
        quantity = random.randint(1,5)
        w.writerow([i, order_id, product_id, quantity])

# 5. payments.csv -> id, order_id, amount, status
statuses = ["paid","pending","failed","refunded"]
# We'll compute amount roughly from order items; but for simplicity randomize +/-
# Build a simple map: order_id -> sum(product price * quantity) minimal estimation
import csv
product_prices = {}
with open("data/products.csv", newline="") as f:
    r = csv.DictReader(f)
    for row in r:
        product_prices[int(row["id"])] = float(row["price"])

order_totals = {}
with open("data/order_items.csv", newline="") as f:
    r = csv.DictReader(f)
    for row in r:
        oid = int(row["order_id"])
        pid = int(row["product_id"])
        qty = int(row["quantity"])
        price = product_prices.get(pid, 100.0)
        order_totals[oid] = order_totals.get(oid, 0.0) + price * qty

with open("data/payments.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id","order_id","amount","status"])
    for i in range(1, NUM_PAYMENTS+1):
        order_id = i
        base = order_totals.get(order_id, round(random.uniform(100,500),2))
        fluct = round(random.uniform(-10, 10), 2)
        amount = max(0.0, round(base + fluct, 2))
        status = random.choices(statuses, weights=[0.7,0.15,0.1,0.05])[0]
        w.writerow([i, order_id, amount, status])

print("Generated CSVs in data/ folder.")
