class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        max_area = 0
        heights.append(0)
        for index, height in enumerate(heights):
            # stack[-1]
            while stack and heights[stack[-1]]>heights[index]:
                pop_index=stack.pop()
                if stack:
                    height=heights[pop_index]
                    width=index-stack[-1]-1
                    max_area=max(max_area, height*width)
                else:
                    height=heights[pop_index]
                    width=index
                    max_area=max(max_area, height*width)
            else:
                stack.append(index)
        return max_area
# 这题要记住，用的是左boundary和右边boundary
# space complexity: O(n)
# time complexity: O(n)
    
        