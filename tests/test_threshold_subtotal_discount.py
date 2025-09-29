import pytest
from domain.pricing import LineItem, ThresholdSubtotalDiscount, compute_subtotal

def test_threshold_subtotal_discount_applies():
    items = [LineItem(sku="A", qty=2, unit_price=60.0)]
    subtotal = compute_subtotal(items)
    strat = ThresholdSubtotalDiscount(threshold=100.0, discount=20.0)
    # subtotal = 120, so discount applies
    assert strat.apply(subtotal, items) == 100.0

def test_threshold_subtotal_discount_not_applies():
    items = [LineItem(sku="A", qty=1, unit_price=60.0)]
    subtotal = compute_subtotal(items)
    strat = ThresholdSubtotalDiscount(threshold=100.0, discount=20.0)
    # subtotal = 60, so discount does not apply
    assert strat.apply(subtotal, items) == 60.0
