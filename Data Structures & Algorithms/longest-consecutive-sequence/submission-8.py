class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums=set(nums)
        max_length=0
        visited=set()
        for num in nums: # [2,20,4,10,3,4,5]
            if num-1 in nums:
                continue
            if num in visited:
                continue
            current_length=1
            while num+1 in nums:
                visited.add(num)
                current_length+=1
                num=num+1
            max_length=max(max_length, current_length)
        return max_length