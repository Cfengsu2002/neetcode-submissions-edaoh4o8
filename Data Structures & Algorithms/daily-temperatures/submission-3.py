class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # also maintain a decreasing stack
        # [30,38,30,36,35,40,28]
        stack=[] 
        answer=[0 for i in range(len(temperatures))] #[1,0,1,0,0,0,0]
        for i, c in enumerate(temperatures): #40 5
            if not stack: # 38 1, 36 3, 35 4
                stack.append((c, i))
            while stack and stack[-1][0]<c:
                last_c, last_i=stack.pop()
                answer[last_i] = i-last_i
            stack.append((c, i))
        return answer
# O(n)
# O(n)