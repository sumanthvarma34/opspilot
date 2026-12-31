from approvals import connect, save, decide

refund = {"action": "refund", "invoice_id": 1, "reason": "duplicate"}

def test_decision_happens_once():
    db = connect(":memory:")
    pid = save(db, refund)
    assert decide(db, pid, True) == "approved"
    assert "already" in decide(db, pid, True)

def test_invoice_cannot_be_refunded_twice():
    db = connect(":memory:")
    first, second = save(db, refund), save(db, refund)
    decide(db, first, True)
    assert "already been refunded" in decide(db, second, True)