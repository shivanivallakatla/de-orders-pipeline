import pytest
from orders_pipeline.cleaning import to_bool, clean_name, size_label, clean_row

def test_to_bool():
    assert to_bool('TRUE') == True
    assert to_bool(' true ') == True
    assert to_bool('False') == False
    assert to_bool('no') == False

def test_clean_name():
    assert clean_name(' name ') == 'Name'

@pytest.mark.parametrize('t_input, t_output', [
    (500, "large"),
    (499.99, "medium"),
    (100, "medium"),
    (99.99, "normal")
])
def test_size_label(t_input, t_output):
    assert size_label(t_input) == t_output

def test_clean_row():
    input_row = { "order_id" : '1001',"customer" : ' customer name ',"amount" : '100',"qty" : '5',"is_member" : 'TRUE'}
    output_row = clean_row(input_row)
    assert output_row["order_id"] == 1001
    assert output_row["customer"] == 'Customer Name'
    assert output_row["total"] == 500
    assert output_row["is_member"] == True
    assert output_row["size"] == 'large'
    
def test_clean_row_value_error():
    input_row_1 = { "order_id" : '1001',"customer" : ' customer name ',"amount" : 'ABC',"qty" : 5,"is_member" : 'TRUE'}
    with pytest.raises(ValueError):
        clean_row(input_row_1)

def test_clean_row_key_error():
    input_row_2 = { "order_id" : '1001',"customer" : ' customer name ',"amount" : '100' ,"is_member" : 'TRUE'}
    with pytest.raises(KeyError):
        clean_row(input_row_2)



    