from src.main.mapper.UserMapper import UserMapper


class UserService:
    def __init__(self):
        self.userMapper = UserMapper()

    def get_product_list(self):
        return self.userMapper.get_all_product_series()

    def search_by_id(self, product_id):
        return self.search_by_id_and_date(product_id, 0, 99)

    def search_by_date(self, start, end):
        return self.search_by_id_and_date(self.get_product_list(), start, end)

    def search_by_id_and_date(self, product_id, start, end):
        return self.userMapper.find_by_id_and_date(product_id, start, end)

    def add_order(self, product_id, start, end, message):
        pass

    def delete_order(self, order_id):
        pass

    def add_product(self, product_name):
        pass

    def delete_product(self, product_id):
        pass

    def refresh(self):
        pass


if __name__ == '__main__':
    pass