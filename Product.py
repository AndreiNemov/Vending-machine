class Product:

    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, vorname):
        if not vorname:
            raise ValueError("Введите name")
        else:
            self._name = vorname

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if value <= 0:
            raise ValueError("Price should be positive")
        else:
            self._price = value

    @property
    def stock(self):
        return self._stock

    @stock.setter
    def stock(self, menge):
        if not isinstance(menge, int):
            raise ValueError("Stock should be int")
        elif menge < 0:
            raise ValueError("Stock should not be negative")

        else:
            self._stock = menge

    @property
    def in_stock(self):
        return self.stock > 0