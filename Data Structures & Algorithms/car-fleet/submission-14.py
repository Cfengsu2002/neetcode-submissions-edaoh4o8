class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        position_time_to_target=[(position[i], (target-position[i])/speed[i]) for i in range(len(position))]
        position_time_to_target.sort()
        position_time_to_target.reverse()
        stack=[]
        for i in range(len(position_time_to_target)):
            if not stack:
                stack.append(position_time_to_target[i][1])
            elif stack[-1]>=position_time_to_target[i][1]:
                    continue
            else:
                stack.append(position_time_to_target[i][1])
        return len(stack)