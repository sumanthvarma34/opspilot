from agent import can_refund, get_invoices

def test_only_the_second_charge_is_a_duplicate():
    ravi = get_invoices("ravi@example.com")
    assert can_refund(2, ravi) and not can_refund(1, ravi)

def test_single_monthly_charge_is_not_refundable():
    assert not can_refund(5, get_invoices("priya@example.com"))