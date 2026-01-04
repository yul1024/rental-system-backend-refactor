import pandas as pd


class UserMapper:
    def __init__(self):
        self.product_df = pd.read_excel('../../../data/product.xlsx', header=0, index_col=0)
        self.order_df = pd.read_excel('../../../data/order.xlsx', header=0, index_col=0)
        self.schedule_df = pd.read_excel('../../../data/schedule.xlsx', header=0, index_col=0)

    def get_all_product_series(self):
        return self.product_df['product_id']

    def find_by_id_and_date(self, product_id, start, end):
        return self.schedule_df.loc[[start, end], product_id]


if __name__ == '__main__':
    userMapper = UserMapper()
    print(userMapper.product_df)
    print(userMapper.order_df)
    print(userMapper.schedule_df)