from __future__ import annotations

from collections import defaultdict
from pathlib import Path

import pytest

from pyfolio_performance import Portfolio


FIXTURES = Path(__file__).parent / "fixtures" / "original_project"


class TestSecurityPerformanceTaxRefundTestCase:
    """
    Port of Portfolio Performance's SecurityPerformanceTaxRefundTestCase.

    Origin JUnit: name.abuchen.portfolio.tests/src/scenarios/SecurityPerformanceTaxRefundTestCase.java
    Origin XML: name.abuchen.portfolio.tests/src/scenarios/security_performance_tax_refund.xml
    Origin XML: name.abuchen.portfolio.tests/src/scenarios/security_performance_tax_refund_all_sold.xml
    """

    @pytest.mark.parametrize(
        ("filename", "expected_holdings", "expected_totals"),
        [
            (
                "security_performance_tax_refund.xml",
                {"Portfolio A": {"Basf SE": 0.1}},
                {"DELIVERY_INBOUND": 765800, "TAX_REFUND": 500},
            ),
            (
                "security_performance_tax_refund_all_sold.xml",
                {"Portfolio A": {}},
                {"DELIVERY_INBOUND": 765800, "SELL": 741000, "TAX_REFUND": 500},
            ),
        ],
    )
    def test_delivery_and_sell_transactions_use_xml_amounts(
        self,
        filename: str,
        expected_holdings: dict[str, dict[str, float]],
        expected_totals: dict[str, int],
    ) -> None:
        portfolio = Portfolio(str(FIXTURES / filename))
        holdings = {
            depot.get_name(): {
                security.get_name(): shares
                for security, shares in depot.get_securities().items()
            }
            for depot in portfolio.get_depots()
        }
        totals: defaultdict[str, int | float] = defaultdict(int)
        for transaction in portfolio.get_total_transactions(Portfolio.TRANSACTION_ALL):
            totals[transaction.type] += transaction.get_value()

        assert holdings == expected_holdings
        assert dict(totals) == expected_totals
