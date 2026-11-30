class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        stock = {}
        for i, elt in enumerate(nums) :
            if elt not in stock :
                stock[elt] = i
            else :
                if (i-stock[elt]) <= k :
                    return True
                stock[elt] = i
        return False 