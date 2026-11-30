class Cashier(object):

    def __init__(self, n, discount, products, prices):
        self.n = n
        self.discount = discount
        self.prices = dict(zip(products, prices))
        self.count = 0

    def getBill(self, product, amount):
        self.count += 1
        bill = sum(self.prices[p] * a for p, a in zip(product, amount))

        if self.count % self.n == 0:
            bill *= (100 - self.discount) / 100.0

        return float(bill)
