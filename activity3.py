class pinecone:
    def __init__(self):
        self.__worth=124819291283
    def sell(self):
        print("selling price: {}".format(self.__worth))
    def setsellingprice(self, price):
        self.__worth = price


scavenge = pinecone()
scavenge.sell()
print("not nice method below")
scavenge.__worth = 10
scavenge.sell()
print("working below")
scavenge.setsellingprice(130000000000)
scavenge.sell()
