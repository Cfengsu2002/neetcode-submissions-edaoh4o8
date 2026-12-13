class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash_map={}
        for i, num in enumerate(nums): 
            hash_map[num]=i
        for i, num in enumerate(nums):
            rest=target-num
            if(rest in hash_map and hash_map[rest]!=i):
                return [min(i, hash_map[rest]), max(i, hash_map[rest])]

        #