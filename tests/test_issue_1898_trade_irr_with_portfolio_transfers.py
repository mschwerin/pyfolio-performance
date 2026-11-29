from __future__ import annotations

from collections import Counter, defaultdict
from pathlib import Path

from pyfolio_performance import Portfolio


FIXTURE = Path(__file__).parent / "fixtures" / "original_project" / "Issue1898TradeIRRwithPortfolioTransfers.xml"


class TestIssue1898TradeIRRwithPortfolioTransfersTest:
    """
    Port of Portfolio Performance's Issue1898TradeIRRwithPortfolioTransfersTest.

    Origin JUnit: name.abuchen.portfolio.tests/src/issues/Issue1898TradeIRRwithPortfolioTransfersTest.java
    Origin XML: name.abuchen.portfolio.tests/src/issues/Issue1898TradeIRRwithPortfolioTransfers.xml
    """

    def test_portfolio_transfer_cross_entries_attach_counterparty_transactions(self) -> None:
        portfolio = Portfolio(str(FIXTURE))
        counts = Counter(
            transaction.type
            for transaction in portfolio.get_total_transactions(Portfolio.TRANSACTION_DEPOT)
        )
        totals: defaultdict[str, int | float] = defaultdict(int)
        for transaction in portfolio.get_total_transactions(Portfolio.TRANSACTION_DEPOT):
            totals[transaction.type] += transaction.get_value()

        assert {account.get_name(): account.get_balance() for account in portfolio.get_accounts()} == {
            "Referenz 1": 0,
            "Referenz 2": 1306857,
        }
        assert {
            depot.get_name(): {
                security.get_name(): shares
                for security, shares in depot.get_securities().items()
            }
            for depot in portfolio.get_depots()
        } == {
            "Depot 1": {},
            "Depot 2": {"MASCH. BERTH. HERMLE AG Inhaber": 0.25},
        }
        assert dict(counts) == {"BUY": 2, "SELL": 1, "TRANSFER_IN": 1, "TRANSFER_OUT": 1}
        assert dict(totals) == {
            "BUY": -1211415,
            "SELL": 1306857,
            "TRANSFER_IN": 1160500,
            "TRANSFER_OUT": -1160500,
        }
