from src.main.service.AdminService import AdminService


class AdminController:
    def __init__(self):
        self.adminService = AdminService()

    def add_product(self, product_id, product):
        self.adminService.add_product(product_id, product)

    def delete_product(self, product_id):
        pass

    def add_order(self, order_id, product_id, start, end, information):
        pass

    def delete_order(self, order_id):
        pass


if __name__ == '__main__':
    pass
