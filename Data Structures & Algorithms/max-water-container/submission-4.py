class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_water=-1
        left=0
        right=len(heights)-1
        while left<right:
            width=right-left
            single_height=min(heights[left], heights[right])
            max_water=max(max_water,width*single_height)
            if(single_height==heights[left]):
                left+=1
            else:
                right-=1
        return max_water
        # O(n)
        # O(1)