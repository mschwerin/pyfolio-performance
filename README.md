# pyfolio-performance

Python library to read Portfolio Performance XML files.

## Features

- Parse Portfolio Performance XML export files
- Access accounts, depots, securities, transactions
- Price history tracking

## Local Development

```bash
# Create virtual environment
python3 -m venv .venv

# Activate
source .venv/bin/activate  # Linux/Mac
# or: .venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt
```

Run the regression tests:

```bash
python -m pytest
ruff check .
```

## Tests

The test suite includes small XML fixtures copied from the upstream Portfolio
Performance project under `tests/fixtures/original_project/`. They cover account
balances, depot holdings, tax/fee transactions, delivery transactions,
portfolio transfers, single-node XML parsing, and class-level cache resets.

Run:

```bash
python -m pytest
ruff check .
```

`*.xml` files are ignored by default to avoid committing personal portfolio data.
Only the public fixture XML files under `tests/fixtures/original_project/` are
explicitly unignored.

## Docs

https://pyfolio-performance.readthedocs.io/en/latest/

## Changelog

See [FIXES.md](FIXES.md) for a record of bugs fixed in this fork.
