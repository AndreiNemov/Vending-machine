class Vending:

    def __init__(self, products, change=100):
        self.products = products
        self.change = change

    def get_product(self, u_num):

        if 1 <= u_num <= len(self.products):

            for index, product in enumerate(self.products, start=1):

                if u_num == index:
                    return product

        else:
            raise ValueError("We do not have it:(.")

    def buy(self, id, money):
        name_product = self.get_product(id)
        if not name_product.in_stock:
            raise ValueError("We do not have it:(.")
        elif money > name_product.price + self.change:
            raise ValueError("We do not have enough change:(.")

        elif money < name_product.price:
            raise ValueError("You do not have enough money:(.")

        else:
            
            returned_change = money - name_product.price

            
            self.change -= returned_change


            name_product.stock -= 1

            return (
                f"That is your order {name_product.name}! "
                f"Change: {returned_change} Euro"
            )