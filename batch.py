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
        return max(self.orders, key = lambda o: o["total"])

    def summary(self):
        return (
            f"{self.count()} : orders | ${self.revenue():.2f} : revenue | {self.members()} : members | {self.biggest()["order_id"]} : biggest"
        )