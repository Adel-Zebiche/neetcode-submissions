class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        if k == 0 :
            return False
        grp = set() 
        for i, elt in enumerate(nums) :
            if elt in grp :
                return True
            elif len(grp) < k :
                grp.add(elt)
            else :
                grp.remove(nums[i-k])
                grp.add(elt)
        return False 