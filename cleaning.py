def to_bool(text):
    return text.strip().lower() == 'true'

def clean_name(text):
    return text.strip().title()

def size_label(text):
    if text >= 500:
        return 'large'
    elif text >= 100:
        return 'medium'
    else:
        return 'normal'

def clean_row(row):
    amount = float(row["amount"])
    qty = int(row["qty"])
    total = amount * qty
    return {
        "order_id" : int(row["order_id"]),
        "customer" : clean_name(row["customer"]),
        "amount" : amount,
        "qty" : qty,
        "total" : total,
        "is_member" : to_bool(row["is_member"]),
        "size" : size_label(total)
    }