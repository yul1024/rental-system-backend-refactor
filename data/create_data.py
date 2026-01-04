import pandas as pd


"""
插入一些模拟的数据，
非标准化操作，仅建表后可以运行一次，
在实际使用中，这里不能运行。
"""


def init_product():
    df = pd.read_excel('./product.xlsx', header=0, index_col=0)
    df.loc[0, ['product_id', 'product']] = ['p001', 'product1']
    df.loc[1, ['product_id', 'product']] = ['p002', 'product2']
    df.loc[2, ['product_id', 'product']] = ['p003', 'product3']
    df.to_excel('./product.xlsx')
    # print(df)


def init_order():
    df = pd.read_excel('./order.xlsx', header=0, index_col=0)
    df.to_excel('./order.xlsx')


def init_schedule():
    df = pd.read_excel('./schedule.xlsx', header=0, index_col=0)
    product_df = pd.read_excel('./product.xlsx', header=0, index_col=0)
    # df.columns = product_df['product_id']
    new_df = pd.DataFrame(data=df, index=df.index, columns=product_df['product_id'])
    new_df.to_excel('./schedule.xlsx')


def main():
    init_product()
    init_order()
    init_schedule()


if __name__ == '__main__':
    main()
