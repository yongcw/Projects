#!/usr/bin/env python3
"""Test import and basic functionality."""
import sys

try:
    print("Importing modules...")
    from data_prep import find_csv_path, load_data, clean_basic_fields
    import pandas as pd
    print("✓ Imports successful")
    
    path = find_csv_path()
    print(f"✓ CSV found: {path}")
    
    print("Loading 5k sample...")
    df = load_data(nrows=5000)
    print(f"✓ Loaded {len(df)} rows")
    
    print("Cleaning...")
    df = clean_basic_fields(df)
    print(f"✓ Cleaned")
    
    if 'salary_mid' in df.columns:
        med_sal = df['salary_mid'].median()
        print(f"✓ Median salary: S${med_sal:,.0f}")
    
    print("\n✅ Pipeline works!")
    sys.exit(0)
except Exception as e:
    print(f"❌ Error: {e}", file=sys.stderr)
    import traceback
    traceback.print_exc()
    sys.exit(1)
