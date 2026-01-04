import pandas as pd


class AdminMapper:
    def __init__(self):
        self.product_df = pd.read_excel('../../../data/product.xlsx', header=0, index_col=0)
        self.order_df = pd.read_excel('../../../data/order.xlsx', header=0, index_col=0)
        self.schedule_df = pd.read_excel('../../../data/schedule.xlsx', header=0, index_col=0)

