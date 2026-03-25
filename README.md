# 🗃 Python CSV Toolkit

Clean, filter, merge, deduplicate, and analyze CSV files from the command line.

**Zero dependencies — pure Python stdlib.**

## Commands

```bash
# File info
python csv_toolkit.py info data.csv

# Column statistics (numeric + categorical)
python csv_toolkit.py stats data.csv

# Remove duplicates by column
python csv_toolkit.py dedupe contacts.csv email

# Merge two CSV files
python csv_toolkit.py merge jan.csv feb.csv combined.csv
```

## Output Example

```
📊 File: customers.csv
   Rows: 12,450
   Columns: 8
   Size: 1,234.5 KB

   Columns:
     - email (12,450/12,450 filled)
     - name (12,103/12,450 filled)
     - country (11,892/12,450 filled)
```

## Use Cases

- Clean up messy data exports
- Deduplicate email lists before campaigns
- Merge monthly reports into yearly
- Quick data profiling before importing to database

## Related

- [python-log-analyzer](https://github.com/spinov001-art/python-log-analyzer) — Parse server logs
- [awesome-python-automation-2026](https://github.com/spinov001-art/awesome-python-automation-2026) — Automation tools

## License

MIT
