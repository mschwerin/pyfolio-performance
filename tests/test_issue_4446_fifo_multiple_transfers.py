from __future__ import annotations

from collections import Counter, defaultdict
from pathlib import Path

from pyfolio_performance import Portfolio


FIXTURE = Path(__file__).parent / "fixtures" / "original_project" / "Issue4446FIFOMultipleTransfers.xml"


class TestIssue4446FIFOMultipleTransfers:
    """
    Port of Portfolio Performance's Issue4446FIFOMultipleTransfers.

    Origin JUnit: name.abuchen.portfolio.tests/src/issues/Issue4446FIFOMultipleTransfers.java
    Origin XML: name.abuchen.portfolio.tests/src/issues/Issue4446FIFOMultipleTransfers.xml
    Origin XML: name.abuchen.portfolio.tests/src/issues/Issue4446FIFOTransferWithSameDayPurchase.xml
    """

    def test_multiple_portfolio_transfers_keep_distinct_same_type_entries(self) -> None:
        portfolio = Portfolio(str(FIXTURE))
        transactions = portfolio.get_total_transactions(Portfolio.TRANSACTION_DEPOT)
        counts = Counter(transaction.type for transaction in transactions)
        totals: defaultdict[str, int | float] = defaultdict(int)
        for transaction in transactions:
            totals[transaction.type] += transaction.get_value()

        assert {
            depot.get_name(): {
                security.get_name(): shares
                for security, shares in depot.get_securities().items()
            }
            for depot in portfolio.get_depots()
        } == {
            "Depot 1": {},
            "Depot 2": {},
            "Depot 3": {"ADIDAS AG NA O.N.": 10.0},
            "Depot 4": {},
        }
        assert dict(counts) == {"BUY": 4, "SELL": 1, "TRANSFER_IN": 3, "TRANSFER_OUT": 3}
        assert dict(totals) == {
            "BUY": -300000,
            "SELL": 300000,
            "TRANSFER_IN": 600000,
            "TRANSFER_OUT": -600000,
        }
