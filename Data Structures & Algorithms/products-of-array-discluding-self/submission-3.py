class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # time complexity: O(n)
        # space complexity: O(n)
        #[1,2]
        #[1,1]
        left_side=[1 for i in range(len(nums))]
        right_side=[1 for i in range(len(nums))]
        for i in range(1, len(nums)):
            left_side[i]=left_side[i-1]*nums[i-1]
        for i in range(len(nums)-2,-1,-1):
            right_side[i]=right_side[i+1]*nums[i+1]
        for i in range(len(left_side)):
            left_side[i]=left_side[i]*right_side[i]
        return left_side