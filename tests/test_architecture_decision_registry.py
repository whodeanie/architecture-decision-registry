from architecture_decision_registry.core import index, risk_report, validate

D={"id":"ADR-1","title":"Use RAG","status":"accepted","owner":"platform","context":"x","decision":"y","consequences":["cost"],"tags":["ai","risk"]}

def test_valid_decision():
    assert validate(D) == []

def test_indexes_and_reports_risk():
    assert index([D])["by_tag"]["ai"] == ["ADR-1"]
    assert risk_report([D]) == ["ADR-1"]
