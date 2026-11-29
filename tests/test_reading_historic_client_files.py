from __future__ import annotations

from pathlib import Path

from pyfolio_performance import Portfolio


FIXTURE = Path(__file__).parent / "fixtures" / "original_project" / "client69.xml"


class TestReadingHistoricClientFilesTest:
    """
    Port of the XML portion of Portfolio Performance's ReadingHistoricClientFilesTest.

    Origin JUnit: name.abuchen.portfolio.tests/src/fileversions/ReadingHistoricClientFilesTest.java
    Origin XML: name.abuchen.portfolio.tests/src/fileversions/client69.xml
    """

    def test_single_transaction_fileversion_fixture_parses_dict_nodes(self) -> None:
        portfolio = Portfolio(str(FIXTURE))

        assert len(portfolio.get_securities()) == 1
        assert {account.get_name(): account.get_balance() for account in portfolio.get_accounts()} == {
            "dividendExdate": 1007
        }
        assert [transaction.type for transaction in portfolio.get_total_transactions(Portfolio.TRANSACTION_ALL)] == [
            "DIVIDENDS"
        ]
        assert portfolio.get_total_transactions(Portfolio.TRANSACTION_ALL)[0].get_value() == 1007
