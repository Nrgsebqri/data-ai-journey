"""Lesson 04 - Sorting and top-N.
Business questions are usually 'who/what is biggest?'.
sort_values orders rows; head(n) keeps the first n.
"""
import pandas as pd

df = pd.read_csv('transactions.csv')
df = df.drop_duplicates().dropna(subset=['customer', 'amount'])

# Biggest transactions first
print(df.sort_values('amount', ascending=False))

# Top 2 customers by total amount
totals = df.groupby('customer')['amount'].sum().sort_values(ascending=False)
print()
print(totals.head(2))

# Average transaction per customer
print()
print(df.groupby('customer')['amount'].mean())
