"""
CSV Toolkit — Clean, filter, merge, and analyze CSV files.
Zero dependencies — pure Python stdlib.

Usage:
    python csv_toolkit.py info data.csv
    python csv_toolkit.py filter data.csv "age > 25"
    python csv_toolkit.py merge file1.csv file2.csv output.csv
    python csv_toolkit.py dedupe data.csv email
    python csv_toolkit.py stats data.csv
"""

import csv
import sys
import os
from collections import Counter


def info(filepath):
    with open(filepath, newline="") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
    
    print(f"\n📊 File: {filepath}")
    print(f"   Rows: {len(rows):,}")
    print(f"   Columns: {len(reader.fieldnames)}")
    print(f"   Size: {os.path.getsize(filepath) / 1024:.1f} KB")
    print(f"\n   Columns:")
    for col in reader.fieldnames:
        non_empty = sum(1 for r in rows if r.get(col, "").strip())
        print(f"     - {col} ({non_empty}/{len(rows)} filled)")


def stats(filepath):
    with open(filepath, newline="") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
    
    print(f"\n📈 Stats for: {filepath}\n")
    for col in reader.fieldnames:
        values = [r[col] for r in rows if r.get(col, "").strip()]
        
        # Try numeric
        nums = []
        for v in values:
            try:
                nums.append(float(v.replace(",", "")))
            except ValueError:
                pass
        
        if nums and len(nums) > len(values) * 0.5:
            print(f"  {col} (numeric):")
            print(f"    Min: {min(nums):.2f} | Max: {max(nums):.2f} | Avg: {sum(nums)/len(nums):.2f}")
        else:
            top = Counter(values).most_common(5)
            print(f"  {col} ({len(set(values))} unique):")
            for val, count in top:
                print(f"    {val[:40]}: {count}")
        print()


def dedupe(filepath, key_column):
    with open(filepath, newline="") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        fields = reader.fieldnames
    
    seen = set()
    unique = []
    for r in rows:
        key = r.get(key_column, "")
        if key not in seen:
            seen.add(key)
            unique.append(r)
    
    output = filepath.replace(".csv", "_deduped.csv")
    with open(output, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(unique)
    
    print(f"✅ Removed {len(rows) - len(unique)} duplicates")
    print(f"   {len(rows)} → {len(unique)} rows")
    print(f"   Saved to: {output}")


def merge(file1, file2, output):
    rows = []
    fields = None
    
    for fp in [file1, file2]:
        with open(fp, newline="") as f:
            reader = csv.DictReader(f)
            if not fields:
                fields = reader.fieldnames
            rows.extend(list(reader))
    
    with open(output, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    
    print(f"✅ Merged {len(rows)} rows into {output}")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python csv_toolkit.py <command> <file> [args]")
        print("Commands: info, stats, dedupe, merge")
        sys.exit(1)
    
    cmd = sys.argv[1]
    if cmd == "info":
        info(sys.argv[2])
    elif cmd == "stats":
        stats(sys.argv[2])
    elif cmd == "dedupe":
        dedupe(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "")
    elif cmd == "merge":
        merge(sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else "merged.csv")
