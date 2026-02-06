import sys
import os

candidates = [
    r"\\wsl.localhost\Ubuntu\home\dsai\Projects\SGJobData.csv",
    '/home/dsai/Projects/SGJobData.csv',
    'SGJobData.csv'
]

path = None
for p in candidates:
    try:
        if os.path.exists(p):
            path = p
            break
    except Exception:
        pass

if path is None:
    print('ERROR: Could not find SGJobData.csv in expected locations. Tried:')
    for p in candidates:
        print(' -', p)
    sys.exit(2)

import pandas as pd

print('Reading:', path)
try:
    df = pd.read_csv(path, low_memory=False)
except Exception as e:
    print('Failed to read CSV:', e)
    sys.exit(3)

print('\n--- Basic Info ---')
print('Rows, Columns:', df.shape)
print('\nColumns and dtypes:')
print(df.dtypes)

print('\n--- Missing values per column ---')
missing = df.isnull().sum()
print(missing[missing>0].sort_values(ascending=False))

print('\n--- Numeric summary ---')
print(df.describe(include=["number"]).T)

print('\n--- Object (categorical) summary: top values for first 10 object cols ---')
obj_cols = df.select_dtypes(include=['object']).columns.tolist()
for c in obj_cols[:10]:
    print('\nColumn:', c)
    try:
        print(df[c].value_counts(dropna=False).head(10))
    except Exception as e:
        print('  Could not compute value counts:', e)

print('\n--- Sample rows (first 10) ---')
print(df.head(10).to_string(index=False))

print('\n--- Done ---')
