# pyfolio-performance

Python library to read Portfolio Performance XML files.

## Features

- Parse Portfolio Performance XML export files
- Access accounts, depots, securities, transactions
- Price history tracking

## Installation

```bash
pip install pyfolio-performance
```

## Local Development

```bash
# Create virtual environment
python3 -m venv venv

# Activate
source venv/bin/activate  # Linux/Mac
# or: venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt

# Test
python -c "
from pyfolio_performance import Portfolio, reset

reset()
port_perf = Portfolio('your_file.xml')

total_in = sum(a.get_balance() for a in port_perf.get_accounts())
depot_value = sum(sec.get_most_recent_value() * shares 
                   for d in port_perf.get_depots() 
                   for sec, shares in d.get_securities().items())

print(f'Pay-in: {total_in/100:.2f} EUR')
print(f'Depot: {depot_value/100:.2f} EUR')
print(f'P/L: {(depot_value-total_in)/100:.2f} EUR')
"
```

## Quick Start

```python
from pyfolio_performance import Portfolio, reset

reset()  # clear any previous state
port_perf = Portfolio('your_file.xml')

# Get accounts and depots
for account in port_perf.get_accounts():
    print(f"{account.get_name()}: {account.get_balance()/100} EUR")

for depot in port_perf.get_depots():
    for sec, shares in depot.get_securities().items():
        print(f"{sec.get_name()}: {shares} shares @ {sec.get_most_recent_value()/100} EUR")
```

## Test Files

- **Official test file:** https://github.com/portfolio-performance/portfolio/blob/master/name.abuchen.portfolio.ui/src/name/abuchen/portfolio/ui/parts/kommer.xml

## Docs

https://pyfolio-performance.readthedocs.io/en/latest/
