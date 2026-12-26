import pytest
from orders_pipeline.batch import OrderBatch

batch_input = [
        {"order_id": 1001, "total": 748.5, "is_member": True},
        {"order_id": 1002, "total": 80.0, "is_member": False},
        {"order_id": 1006, "total": 120.0, "is_member": True}
    ]

batch = OrderBatch(batch_input)

def test_count():
    assert batch.count() == 3

def test_revenue():
    assert batch.revenue() == 948.5

def test_members():
    assert batch.members() == 2

def test_biggest():
    output_biggest_order = {"order_id": 1001, "total": 748.5, "is_member": True}
    assert batch.biggest() == output_biggest_order

def test_summary():

    batch_output = "3 : orders | $948.50 : revenue | 2 : members | 1001 : biggest"
    assert batch.summary() == batch_output

def test_empty_input_batch():

    empty_batch = OrderBatch([])
    empty_output = "0 : orders | $0.00 : revenue | 0 : members | 0 : biggest"
    assert empty_batch.count() == 0
    assert empty_batch.revenue() == 0
    assert empty_batch.biggest() == None
    assert empty_batch.summary() == empty_output

