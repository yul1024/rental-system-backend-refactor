import pandas as pd


class Product:
    def __init__(self):
        self.product = pd.read_excel('../../../data/product.xlsx', header=0, index_col=0)

    def get_product(self):
        return self.product

    def save_product(self):
        self.product.to_excel('../../../data/product.xlsx')


if __name__ == '__main__':
    product = Product()
    product.get_product()
