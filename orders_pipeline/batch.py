class OrderBatch:

    def __init__(self,orders):
        self.orders = orders
    
    def count(self):
        return len(self.orders)

    def revenue(self):
        return sum(o["total"] for o in self.orders)

    def members(self):
        return sum(1 for o in self.orders if o["is_member"])

    def biggest(self):
        if self.count() == 0:
            return None
        return max(self.orders, key = lambda o: o["total"])

    def summary(self):
        big = self.biggest()
        if big is None:
            biggest_id = 0
        else:
            biggest_id = big['order_id']
        return (
            f"{self.count()} : orders | ${self.revenue():.2f} : revenue | {self.members()} : members | {biggest_id} : biggest"
        )