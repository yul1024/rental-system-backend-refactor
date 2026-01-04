import pandas as pd


"""
模拟这里是一个mysql数据库。
这里会创建3张表，仅初始化必要的index和column，没有测试数据。
"""


def create_product():
    columns = ['product_id', 'product']
    df = pd.DataFrame(columns=columns)
    df.to_excel('./product.xlsx')


def create_order():
    columns = ['order_id', 'product_id', 'start', 'end', 'information']
    df = pd.DataFrame(columns=columns)
    df.to_excel('./order.xlsx')


def create_schedule():
    df = pd.DataFrame(index=[i for i in range(0, 100)])
    df.to_excel('./schedule.xlsx')


def main():
    create_product()
    create_order()
    create_schedule()


if __name__ == '__main__':
    main()
