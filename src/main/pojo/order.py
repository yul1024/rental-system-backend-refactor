import pandas as pd


class Order:
    def __init__(self):
        self.order = pd.read_excel('../../../data/order.xlsx', header=0, index_col=0)

    def get_order(self):
        return self.order

    def save_order(self):
        self.order.to_excel('../../../data/order.xlsx')


if __name__ == '__main__':
    order = Order()
    order.get_order()
    order.save_order()
