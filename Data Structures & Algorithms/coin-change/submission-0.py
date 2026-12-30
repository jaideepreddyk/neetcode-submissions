class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        rem = amount
        coins.sort(reverse=True)
        i,change = 0,0
        while i<len(coins) and amount>0:
            if amount>=coins[i]:
                rem = amount%coins[i]
                multiplier = int(amount/coins[i])
                change += multiplier
                amount = rem
            i+=1
        if rem>0:
            return -1
        return change
