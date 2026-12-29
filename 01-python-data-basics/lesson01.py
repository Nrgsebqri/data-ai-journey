"""Lesson 01 - DataFrame, filtering, groupby.
A DataFrame is a table in code: each row is one event (a transaction),
each column is one attribute of that event (date, customer, amount, type).
"""
import pandas as pd

df = pd.DataFrame([
    ['1405/10/08', 'Narges', 500, 'purchase'],
    ['1405/10/08', 'Ali', 2000, 'transfer'],
    ['1405/10/09', 'Narges', 300, 'purchase'],
], columns=['date', 'customer', 'amount', 'type'])

print(df)

# Filtering: keep only Narges rows, sum their amounts
print('Narges total:', df[df.customer == 'Narges'].amount.sum())

# Groupby: bucket rows by customer, sum amount per bucket
print(df.groupby('customer')['amount'].sum())

# Same idea, grouped by transaction type
print(df.groupby('type')['amount'].sum())
