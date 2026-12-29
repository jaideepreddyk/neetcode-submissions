# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:

    def merge(self, left_arr, right_arr):
        merged_arr = []
        # 2 pointer technique
        i = j = 0
        while i<len(left_arr) and j<len(right_arr):
                if left_arr[i].key<=right_arr[j].key:
                    merged_arr.append(left_arr[i])
                    i += 1
                else:
                    merged_arr.append(right_arr[j])
                    j += 1
        
        if i<len(left_arr):
             merged_arr.extend(left_arr[i:])
        elif j<len(right_arr):
             merged_arr.extend(right_arr[j:])
        
        return merged_arr

    def mergeSort(self, pairs: List[Pair]) -> List[Pair]:
        if len(pairs)<2:
            return pairs

        # break it in the middle
        mid = int(len(pairs)/2)
        left = 0
        right = len(pairs)

        left_arr = pairs[left:mid]
        right_arr = pairs[mid:right]

        merged_arr = self.merge(self.mergeSort(left_arr),self.mergeSort(right_arr))

        return merged_arr