from __future__ import annotations

from collections import defaultdict
from pathlib import Path

import pytest

from pyfolio_performance import Portfolio


FIXTURES = Path(__file__).parent / "fixtures" / "original_project"


class TestAccountPerformanceTaxRefundTestCase:
    """
    Port of Portfolio Performance's AccountPerformanceTaxRefundTestCase.

    Origin JUnit: name.abuchen.portfolio.tests/src/scenarios/AccountPerformanceTaxRefundTestCase.java
    Origin XML: name.abuchen.portfolio.tests/src/scenarios/account_performance_tax_refund.xml
    """

    @pytest.mark.parametrize(
        ("fixture", "expected_balance", "expected_totals"),
        [
            (
                FIXTURES / "account_performance_tax_refund.xml",
                {"Account A": 990000},
                {"DEPOSIT": 1000000, "TAXES": -20000, "TAX_REFUND": 10000},
            ),
        ],
    )
    def test_account_transaction_signs_and_balances(
        self,
        fixture: Path,
        expected_balance: dict[str, int],
        expected_totals: dict[str, int],
    ) -> None:
        portfolio = Portfolio(str(fixture))
        totals: defaultdict[str, int] = defaultdict(int)
        for transaction in portfolio.get_total_transactions(Portfolio.TRANSACTION_ACCOUNT):
            totals[transaction.type] += transaction.get_value()

        assert {account.get_name(): account.get_balance() for account in portfolio.get_accounts()} == expected_balance
        assert dict(totals) == expected_totals
