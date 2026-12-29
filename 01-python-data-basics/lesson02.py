"""Lesson 02 - Reading a real CSV and inspecting data quality.
Real data is messy: missing values and duplicates are normal.
First job of a data engineer: look before you trust.
"""
import pandas as pd

df = pd.read_csv('transactions.csv')

print('Shape (rows, columns):', df.shape)
print(df.head())
print()
print('Missing values per column:')
print(df.isna().sum())
print()
print('Duplicate rows:', df.duplicated().sum())
