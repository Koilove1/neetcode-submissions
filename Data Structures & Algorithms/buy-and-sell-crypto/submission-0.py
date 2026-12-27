class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # Step 1: start with the first day's price as the cheapest
        cheapest = prices[0]

        # Step 2: we haven't made any money yet
        best_profit = 0

        # Step 3: look at each price, one at a time
        for price in prices:

            # Step 4: did we find a new cheapest price?
            if price < cheapest:
                cheapest = price

            # Step 5: what would we make if we sold today?
            profit = price - cheapest

            # Step 6: is that our best profit so far?
            if profit > best_profit:
                best_profit = profit

        # Step 7: give back the answer
        return best_profit