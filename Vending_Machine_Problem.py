class VendingMachine:
    def __init__(self, num_items : int, item_price : int):
        self.num_items = num_items
        self.item_price = item_price
        
    def buy (self, req_items:int, money:int) :
        self.req_items = req_items
        if req_items > self.num_items :
            raise ValueError("Not enough items in the machine")
            
        total_cost = self.req_items * self.item_price
        if money < total_cost : 
            raise ValueError("Not enough coins")
            
        self.num_items -= self.req_items
        return(money-total_cost)