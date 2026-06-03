import pandas as pd
import numpy as np

np.random.seed(42)
num_rows = 500

data = {
    'Type': np.random.choice(['Debit', 'Credit', 'Transfer'], num_rows),
    'Sales': np.random.uniform(150, 2500, num_rows),
    'Order Profit Per Order': np.random.uniform(-300, 800, num_rows),
    'Order Item Discount': np.random.uniform(5, 150, num_rows),
    'Order Item Discount Rate': np.random.uniform(0.0, 0.4, num_rows),
    'Order Item Profit Ratio': np.random.uniform(-0.6, 0.8, num_rows),
    'Customer Id': np.random.randint(10001, 10060, num_rows),
    'Customer Fname': np.random.choice(['Kunal', 'Amit', 'Rahul', 'Sonia', 'Anjali', 'Deepak'], num_rows),
    'Customer Lname': np.random.choice(['Samal', 'Sharma', 'Das', 'Patel', 'Kumar', 'Mishra'], num_rows),
    'Customer Segment': np.random.choice(['Consumer', 'Corporate', 'Home Office'], num_rows),
    'Market': np.random.choice(['PACIFIC', 'EUROPE', 'AFRICA', 'LATAM', 'USCA'], num_rows),
    'Order Region': np.random.choice(['South Asia', 'Western Europe', 'North Africa', 'Central America'], num_rows),
    'Category Name': np.random.choice(['Cardio Equipment', 'Water Sports', 'Camping & Hiking', 'Electronics'], num_rows),
    'Product Name': np.random.choice(['Smart Watch', 'Perfect Fitness Stirrup', 'Running Shoes', 'Tent'], num_rows)
}

df_mock = pd.DataFrame(data)

df_mock.to_csv('DataCoSupplyChainDataset.csv', index=False)
print("✅ SUCCESS! Data has been created in DataCoSupplyChainDataset.csv")