class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profits = []
    

        #bp: buying price , sp: selling price
        bp , sp = 0 , 1

        profit = 0

        while sp < len(prices):
            if prices[sp] > prices[bp]:
                profit = max(profit , prices[sp] - prices[bp])
            else:
                bp = sp
            sp += 1
        
        return profit
        
        

     
    

        

    
            



        