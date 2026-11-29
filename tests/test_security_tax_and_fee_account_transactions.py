from __future__ import annotations

from collections import Counter, defaultdict
from pathlib import Path

import pytest

from pyfolio_performance import Portfolio, Security


FIXTURE = Path(__file__).parent / "fixtures" / "original_project" / "security_tax_and_fee_account_transactions.xml"


class TestSecurityTaxAndFeeAccountTransactionsTestCase:
    """
    Port of Portfolio Performance's SecurityTaxAndFeeAccountTransactionsTestCase.

    Origin JUnit: name.abuchen.portfolio.tests/src/scenarios/SecurityTaxAndFeeAccountTransactionsTestCase.java
    Origin XML: name.abuchen.portfolio.tests/src/scenarios/security_tax_and_fee_account_transactions.xml
    """

    def test_adidas_transactions_are_deduplicated(self) -> None:
        portfolio = Portfolio(str(FIXTURE))

        counts = Counter(
            transaction.type
            for transaction in portfolio.get_total_transactions(Portfolio.TRANSACTION_ALL)
        )
        assert dict(counts) == {
            "BUY": 1,
            "DEPOSIT": 1,
            "FEES": 1,
            "FEES_REFUND": 1,
            "TAXES": 1,
            "TAX_REFUND": 1,
        }
        assert {
            depot.get_name(): {
                security.get_name(): shares
                for security, shares in depot.get_securities().items()
            }
            for depot in portfolio.get_depots()
        } == {"Portfolio": {"Adidas AG": 0.1}}

    def test_security_lookup_and_price_scale(self) -> None:
        portfolio = Portfolio(str(FIXTURE))
        securities = {security.get_name(): security for security in portfolio.get_securities()}

        assert securities["Sap AG"].ticker_symbol == "SAP.DE"
        assert securities["Sap AG"].currency_code == "EUR"
        assert securities["Sap AG"].get_most_recent_value() == pytest.approx(0.8463)
        assert Security.get_security_by_name("Adidas AG") is securities["Adidas AG"]
        assert portfolio.get_investment_into(securities["Adidas AG"], before="2099-12-31") != 0
        assert portfolio.get_investment_into(securities["Adidas AG"], before="1900-01-01") == 0

        totals: defaultdict[str, int | float] = defaultdict(int)
        for transaction in portfolio.get_total_transactions(Portfolio.TRANSACTION_ACCOUNT):
            totals[transaction.type] += transaction.get_value()
        assert dict(totals) == {
            "BUY": -153300,
            "DEPOSIT": 1000000,
            "FEES": -1000,
            "FEES_REFUND": 500,
            "TAXES": -2500,
            "TAX_REFUND": 500,
        }
