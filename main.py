import sqlite3
import pandas as pd

conn = sqlite3.connect('retail_kaggle.db')

for name in ['customers', 'orders', 'order_items', 'products', 'returns', 'reviews']:
    df = pd.read_csv(f'{name}.csv')
    df.to_sql(name, conn, if_exists='replace', index=False)
    print(f"{name}: {df.shape} rows/cols")
    print("Columns:", list(df.columns))
    print(df.head(2).to_string())
    print("---")

conn.commit()
print("Sab tables ban gayi!")
conn.close()

import sqlite3
import pandas as pd
conn = sqlite3.connect('retail_kaggle.db')

# Q1: Total Sale kitni hui? (Sirf Delivered orders ki)
print("\n--- Q1: Total Delivered Sale ---")
q1 = "SELECT COUNT(*) as total_orders, ROUND(SUM(order_total),0) as total_sale FROM orders WHERE order_status='Delivered'"
print(pd.read_sql_query(q1, conn))

# Q2: Kis Category me sabse zyada Sale?
print("\n--- Q2: Category Wise Sale (Top 5) ---")
q2 = """
SELECT products.category, ROUND(SUM(order_items.line_total),0) as sale
FROM order_items
JOIN products ON order_items.product_id = products.product_id
GROUP BY products.category
ORDER BY sale DESC LIMIT 5
"""
print(pd.read_sql_query(q2, conn))

# Q3: Top 5 Customers - Kisne sabse zyada kharch kiya?
print("\n--- Q3: Top 5 Customers ---")
q3 = """
SELECT customers.first_name, customers.city, ROUND(SUM(orders.order_total),0) as total_spent
FROM orders
JOIN customers ON orders.customer_id = customers.customer_id
WHERE orders.order_status='Delivered'
GROUP BY customers.customer_id
ORDER BY total_spent DESC LIMIT 5
"""
print(pd.read_sql_query(q3, conn))

# Q4: Payment Method - Log kaise pay karte hain?
print("\n--- Q4: Payment Method Wise Orders ---")
q4 = "SELECT payment_method, COUNT(*) as total FROM orders GROUP BY payment_method ORDER BY total DESC"
print(pd.read_sql_query(q4, conn))

conn.close()

