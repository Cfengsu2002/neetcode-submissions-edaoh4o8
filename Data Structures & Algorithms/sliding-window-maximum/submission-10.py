class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        # for this question first thing comes to my mind is increasing or decreasing queue
        # decreasing queue [1, 2, 1, 0, 4] [2]
        # decrease_queue=[] 
        # answer =[]
        decrease_queue=deque()
        answer = []
        r=0
        # we can store index in decrease_queue
        while r < len(nums): #1
            # keep decrease
            while decrease_queue and nums[decrease_queue[-1]]<nums[r]:
                decrease_queue.pop()  #2
            decrease_queue.append(r) #[1, 2
            left_window=max(0, r-k+1) #1,
            while decrease_queue[0] <left_window: #
                decrease_queue.popleft()
            if(r-left_window+1==k): 
                answer.append(nums[decrease_queue[0]]) #2
            r+=1
        return answer
