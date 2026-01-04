import pandas as pd
from src.main.pojo.product import Product


"""对于product的增减，是一对键值对。未检验id是否重复，未设置与schedule的同步"""
class Product_Controller:
    def __init__(self):
        self.product_list = Product()

    def add_product(self, id, product):
        self.product_list.product.loc[len(self.product_list.product.index), ['id', 'product']] = [id, product]
        self.product_list.save_product()

    def delete_product_by_id(self, id):
        self.product_list.product.drop(self.product_list.product[self.product_list.product['id'] == id].index, inplace=True)
        self.product_list.product.reset_index(drop=True, inplace=True)
        self.product_list.save_product()


if __name__ == '__main__':
    a = Product_Controller()
    print(a.product_list.product)
    a.add_product('p001', 'product1')
    print(a.product_list.product)
    a.add_product('p002', 'product2')
    print(a.product_list.product)
    a.delete_product_by_id('p001')
    print(a.product_list.product)
