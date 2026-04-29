import pandas as pd
import numpy as np
import random
from faker import Faker
from datetime import datetime, timedelta

fake = Faker()

NUM_CUSTOMERS = 500
NUM_PRODUCTS = 10

def generate_customers():
    data = []
    for i in range(NUM_CUSTOMERS):
        data.append({
            "customer_id": i + 1,
            "name": fake.name(),
            "email": fake.email(),
            "signup_date": fake.date_between(start_date='-2y', end_date='today'),
            "country": fake.country()
        })
    return pd.DataFrame(data)

def generate_products():
    products = [
        "Protein", "Vitamins", "Yoga Plan", "Meditation App",
        "Fitness Coaching", "Sleep Aid", "Detox Kit",
        "Energy Booster", "Skin Care Pack", "Mental Wellness Course"
    ]

    data = []
    for i, name in enumerate(products):
        data.append({
            "product_id": i + 1,
            "product_name": name,
            "price": round(random.uniform(10, 100), 2),
            "is_subscription": random.choice([True, False])
        })
    return pd.DataFrame(data)

def generate_subscriptions(customers, products):
    subs = []
    sub_id = 1

    sub_products = products[products["is_subscription"] == True]

    for _, customer in customers.iterrows():
        if random.random() < 0.6:
            product = sub_products.sample(1).iloc[0]

            start_date = fake.date_between(start_date='-1y', end_date='today')
            end_date = start_date + timedelta(days=random.choice([30, 60, 90, 180]))

            subs.append({
                "subscription_id": sub_id,
                "customer_id": customer.customer_id,
                "product_id": product.product_id,
                "start_date": start_date,
                "end_date": end_date if random.random() < 0.3 else None,
                "status": "cancelled" if random.random() < 0.3 else "active"
            })

            sub_id += 1

    return pd.DataFrame(subs)

def generate_orders(customers, products):
    orders = []
    order_items = []

    order_id = 1
    item_id = 1

    for _ in range(1500):
        customer = customers.sample(1).iloc[0]
        order_date = fake.date_between(start_date='-1y', end_date='today')

        orders.append({
            "order_id": order_id,
            "customer_id": customer.customer_id,
            "order_date": order_date
        })

        for _ in range(random.randint(1, 3)):
            product = products.sample(1).iloc[0]

            order_items.append({
                "order_item_id": item_id,
                "order_id": order_id,
                "product_id": product.product_id,
                "quantity": random.randint(1, 3),
                "price": product.price
            })
            item_id += 1

        order_id += 1

    return pd.DataFrame(orders), pd.DataFrame(order_items)

def generate_events(customers):
    events = []
    event_types = ["login", "purchase", "cancel_subscription", "view_product"]

    for _ in range(3000):
        customer = customers.sample(1).iloc[0]

        events.append({
            "event_id": random.randint(100000, 999999),
            "customer_id": customer.customer_id,
            "event_type": random.choice(event_types),
            "event_timestamp": fake.date_time_between(start_date='-1y', end_date='now')
        })

    return pd.DataFrame(events)

if __name__ == "__main__":
    customers = generate_customers()
    products = generate_products()
    subscriptions = generate_subscriptions(customers, products)
    orders, order_items = generate_orders(customers, products)
    events = generate_events(customers)

    customers.to_csv("customers.csv", index=False)
    products.to_csv("products.csv", index=False)
    subscriptions.to_csv("subscriptions.csv", index=False)
    orders.to_csv("orders.csv", index=False)
    order_items.to_csv("order_items.csv", index=False)
    events.to_csv("events.csv", index=False)

    print("Datasets generated successfully!")