from src.main.service.UserService import UserService


class UserController:
    def __init__(self):
        self.userService = UserService()

    # 查询某件婚纱预定信息
    def search_booking_by_id(self, product_id):
        self.userService.search_by_id(product_id)
        return # {order1:[start, end], order2:[start, end]}

    # 查询一段时间已预定状况
    def search_booking_by_date(self, start, end):
        self.userService.get_product_list()
        self.userService.search_by_date(start, end)
        return # [id1, id2]

    # 添加订单
    def add_order(self, product_id, start, end, message):
        if self.userService.search_by_id_and_date == null:
            self.userService.add_order(product_id, start, end, message)
        else:
            return "已有订单"

    # 删除订单
    def delete_order(self, order_id):
        self.userService.delete_order(order_id)

    # 添加商品
    def add_product(self, product_name):
        self.userService.add_product(product_name)
        self.userService.refresh()

    # 删除商品
    def delete_product(self, product_id):
        self.userService.delete_product(product_id)
        self.userService.refresh()


if __name__ == '__main__':
    pass