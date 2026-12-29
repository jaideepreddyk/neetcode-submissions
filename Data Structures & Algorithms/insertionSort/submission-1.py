# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:
        states = list()
        if not pairs:
            return states
        states.append([x for x in pairs])
        if len(pairs) < 2:
            return states
        for i in range(1,len(pairs)):
            j = i-1
            while(j>=0 and pairs[j].key > pairs[j+1].key):
                # swap
                temp = pairs[j+1]
                pairs[j+1] = pairs[j]
                pairs[j] = temp
                j -= 1
            states.append([x for x in pairs])
        
        return states
