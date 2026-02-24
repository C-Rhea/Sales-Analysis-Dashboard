"""
Generate a realistic synthetic sales dataset for the Sales Analytics Dashboard.
"""
import os
import random
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

random.seed(42)
np.random.seed(42)

# --- Configuration ---
NUM_ROWS = 5000
START_DATE = datetime(2023, 1, 1)
END_DATE = datetime(2025, 12, 31)

PRODUCTS = {
    "Electronics": [
        ("Wireless Earbuds", 49.99),
        ("Smartphone Case", 19.99),
        ("USB-C Hub", 34.99),
        ("Bluetooth Speaker", 79.99),
        ("Laptop Stand", 44.99),
        ("Webcam HD", 59.99),
        ("Mechanical Keyboard", 89.99),
        ("Gaming Mouse", 54.99),
    ],
    "Clothing": [
        ("Cotton T-Shirt", 24.99),
        ("Denim Jeans", 59.99),
        ("Running Shoes", 99.99),
        ("Winter Jacket", 129.99),
        ("Baseball Cap", 18.99),
        ("Wool Scarf", 29.99),
    ],
    "Home & Kitchen": [
        ("Coffee Maker", 69.99),
        ("Blender Pro", 49.99),
        ("Non-Stick Pan Set", 39.99),
        ("Smart Thermostat", 149.99),
        ("LED Desk Lamp", 34.99),
        ("Air Purifier", 119.99),
    ],
    "Books & Media": [
        ("Bestseller Novel", 14.99),
        ("Coding Handbook", 39.99),
        ("Vinyl Record", 24.99),
        ("Art Print Set", 19.99),
    ],
    "Sports & Outdoors": [
        ("Yoga Mat", 29.99),
        ("Water Bottle", 14.99),
        ("Camping Tent", 199.99),
        ("Cycling Gloves", 24.99),
        ("Resistance Bands", 19.99),
    ],
}

REGIONS = ["North America", "Europe", "Asia Pacific", "Latin America", "Middle East & Africa"]
REGION_WEIGHTS = [0.35, 0.28, 0.22, 0.10, 0.05]

# --- Generate Data ---
records = []
date_range_days = (END_DATE - START_DATE).days

for i in range(1, NUM_ROWS + 1):
    # Date with slight seasonal bias (more sales in Q4)
    day_offset = random.randint(0, date_range_days)
    date = START_DATE + timedelta(days=day_offset)
    month = date.month
    # Boost Q4 probability
    if month in [10, 11, 12] and random.random() < 0.3:
        day_offset = random.randint(0, date_range_days)
        date = START_DATE + timedelta(days=day_offset)

    # Pick category and product
    category = random.choice(list(PRODUCTS.keys()))
    product_name, unit_price = random.choice(PRODUCTS[category])

    # Small price variation ±10%
    unit_price = round(unit_price * np.random.uniform(0.90, 1.10), 2)

    # Quantity (1-8, weighted toward lower)
    quantity = int(np.random.exponential(2)) + 1
    quantity = min(quantity, 10)

    # Revenue
    revenue = round(unit_price * quantity, 2)

    # Region
    region = np.random.choice(REGIONS, p=REGION_WEIGHTS)

    records.append({
        "Order ID": f"ORD-{i:05d}",
        "Date": date.strftime("%Y-%m-%d"),
        "Product": product_name,
        "Category": category,
        "Region": region,
        "Quantity": quantity,
        "Unit Price": unit_price,
        "Revenue": revenue,
    })

df = pd.DataFrame(records)
df = df.sort_values("Date").reset_index(drop=True)

os.makedirs("data", exist_ok=True)
df.to_csv("data/sales_data.csv", index=False)

print(f"✅ Generated {len(df)} sales records → data/sales_data.csv")
print(f"   Date range: {df['Date'].min()} to {df['Date'].max()}")
print(f"   Categories: {df['Category'].nunique()}")
print(f"   Products:   {df['Product'].nunique()}")
print(f"   Regions:    {df['Region'].nunique()}")
print(f"   Total Revenue: ${df['Revenue'].sum():,.2f}")
