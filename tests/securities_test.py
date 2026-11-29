from pyfolio_performance import Security


def test_mostrecentvalue():
    security = Security({
        "name": "Test Security",
        "num": 0,
        "isin": "DE0005190003",
        "prices": {"price": [{"@t": "2024-01-01", "@v": "1230000"}]},
    })

    found_security = Security.get_security_by_isin("DE0005190003")

    assert found_security == security
    assert found_security is not None
    assert found_security.get_most_recent_value() == 1.23
