from __future__ import annotations

from pathlib import Path

from pyfolio_performance import Portfolio, Security


FIXTURE = Path(__file__).parent / "fixtures" / "original_project" / "IssueUmarshallingArraysArrayList.xml"


class TestIssueUmarshallingArraysArrayListTest:
    """
    Port of Portfolio Performance's IssueUmarshallingArraysArrayListTest.

    Origin JUnit: name.abuchen.portfolio.tests/src/issues/IssueUmarshallingArraysArrayListTest.java
    Origin XML: name.abuchen.portfolio.tests/src/issues/IssueUmarshallingArraysArrayList.xml
    """

    def test_empty_account_and_depot_nodes_are_valid(self) -> None:
        portfolio = Portfolio(str(FIXTURE))

        assert portfolio.get_securities() == []
        assert {account.get_name(): account.get_balance() for account in portfolio.get_accounts()} == {"asdf": 0}
        assert {
            depot.get_name(): {
                security.get_name(): shares
                for security, shares in depot.get_securities().items()
            }
            for depot in portfolio.get_depots()
        } == {"sadf": {}}
        assert portfolio.get_total_transactions(Portfolio.TRANSACTION_ALL) == []
        assert Security.get_security_by_name("missing") is None

    def test_loading_second_portfolio_resets_global_security_maps(self) -> None:
        """
        Python-specific regression using this JUnit class's fixture.

        Origin JUnit: name.abuchen.portfolio.tests/src/issues/IssueUmarshallingArraysArrayListTest.java
        Origin XML: name.abuchen.portfolio.tests/src/scenarios/security_performance_tax_refund.xml
        Origin XML: name.abuchen.portfolio.tests/src/issues/IssueUmarshallingArraysArrayList.xml
        """
        first_fixture = (
            Path(__file__).parent
            / "fixtures"
            / "original_project"
            / "security_performance_tax_refund.xml"
        )
        first = Portfolio(str(first_fixture))
        assert [security.get_name() for security in first.get_securities()] == ["Basf SE"]
        assert Security.get_security_by_name("Basf SE") is not None

        second = Portfolio(str(FIXTURE))
        assert second.get_securities() == []
        assert Security.get_security_by_name("Basf SE") is None
