class Cashier(object):
    
    def __init__(self, n, discount, products, prices):
        self.lucky_n=n
        self.discount=discount
        self.products=products
        self.prices=prices
        self.luck_counter=0


    def getBill(self, product, amount):
        self.luck_counter=self.luck_counter+1
        print(self.luck_counter)
        payment=0
        for i in range(len(product)):
            product_id=product[i]
            for j in range(len(self.products)):
                if self.products[j]==product_id:
                    payment+=float(amount[i]*(self.prices[j]))
        
        if self.luck_counter % self.lucky_n==0:
            payment=(payment-(payment*(float(self.discount)/100)))
            return payment
        
        return payment


        


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)