import csv
import sys
from collections import Counter, defaultdict

candidates = [
    r"\\wsl.localhost\Ubuntu\home\dsai\Projects\SGJobData.csv",
    '/home/dsai/Projects/SGJobData.csv',
    'SGJobData.csv'
]
path = None
for p in candidates:
    try:
        if __import__('os').path.exists(p):
            path = p
            break
    except Exception:
        pass
if path is None:
    print('ERROR: Could not find SGJobData.csv. Tried:')
    for p in candidates:
        print(' -', p)
    sys.exit(2)

print('Reading (stream):', path)

max_rows = 200000
sample_rows = []
rows = 0

with open(path, newline='', encoding='utf-8', errors='replace') as f:
    reader = csv.reader(f)
    try:
        header = next(reader)
    except StopIteration:
        print('Empty CSV')
        sys.exit(0)

    cols = len(header)
    col_names = header
    null_counts = [0]*cols
    nonnull_counts = [0]*cols
    numeric_counts = [0]*cols
    numeric_sums = [0.0]*cols
    numeric_mins = [None]*cols
    numeric_maxs = [None]*cols
    counters = [Counter() for _ in range(cols)]

    for row in reader:
        rows += 1
        if len(row) < cols:
            row += ['']*(cols - len(row))
        for i, v in enumerate(row[:cols]):
            if v is None or v.strip()=='' or v.strip().lower() in ['nan','none','null']:
                null_counts[i] += 1
            else:
                nonnull_counts[i] += 1
                if rows <= 100000:
                    counters[i][v] += 1
                # try numeric
                try:
                    x = float(v.replace(',',''))
                    numeric_counts[i] += 1
                    numeric_sums[i] += x
                    if numeric_mins[i] is None or x < numeric_mins[i]:
                        numeric_mins[i] = x
                    if numeric_maxs[i] is None or x > numeric_maxs[i]:
                        numeric_maxs[i] = x
                except Exception:
                    pass
        if len(sample_rows) < 10:
            sample_rows.append(row)
        if rows >= max_rows:
            break

print('\n--- Basic Info ---')
print('Processed rows (stream):', rows)
print('Columns:', cols)
print('\nColumns:')
for i, name in enumerate(col_names):
    print(f"- {name}: non-null={nonnull_counts[i]}, null={null_counts[i]}")

print('\n--- Numeric summary (columns with numeric values) ---')
for i, name in enumerate(col_names):
    if numeric_counts[i]>0:
        mean = numeric_sums[i]/numeric_counts[i]
        print(f"- {name}: count={numeric_counts[i]}, mean={mean:.4g}, min={numeric_mins[i]}, max={numeric_maxs[i]}")

print('\n--- Top categorical values (first 10 object columns) ---')
obj_cols = [i for i in range(cols) if numeric_counts[i]==0]
for i in obj_cols[:10]:
    print(f"\nColumn: {col_names[i]}")
    for v,c in counters[i].most_common(10):
        print(f"  {v!r}: {c}")

print('\n--- Sample rows (first 10) ---')
print(','.join(col_names))
for r in sample_rows:
    print(','.join(r))

print('\n--- Done ---')
