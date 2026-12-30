class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        rem = amount
        coins.sort(reverse=True)
        final_change = -1

        while coins:
            i,change =0,0
            rem = amount
            while i<len(coins) and rem>0:
                if rem>=coins[i]:
                    curr_rem = rem%coins[i]
                    multiplier = int(rem/coins[i])
                    change += multiplier
                    rem = curr_rem
                i+=1
            if rem==0:
                if final_change==-1:
                    final_change = change
                else:
                    final_change = min(final_change,change)
            coins.pop(0)
        return final_change
