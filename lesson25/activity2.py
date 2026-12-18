class computer:
    def __init__(self):
        self.__maxprice = 900

    def sell(self):
        print(self.__maxprice)

    def setMaxPrice(self,price):
        self.__maxprice = price

newprice = computer()
newprice.sell()
newprice.__maxprice = 1000
newprice.sell()
newprice.setMaxPrice(1000)
newprice.sell()

