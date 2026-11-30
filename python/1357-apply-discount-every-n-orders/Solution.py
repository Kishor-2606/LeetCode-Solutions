class Cashier(object):
    
    def __init__(self, n, discount, products, prices):
        self.lucky_n=n
        self.discount=discount
        self.products={}
        self.luck_counter=0

        for i in zip(products,prices):
            self.products[i[0]]=i[1]



    def getBill(self, product, amount):
        self.luck_counter=self.luck_counter+1
        payment=0
        for i in range(len(product)):
            payment+=float(amount[i]*(self.products[product[i]]))
        
        if self.luck_counter % self.lucky_n==0:
            payment=(payment-(payment*(float(self.discount)/100)))
            return payment
        
        return payment


        


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)