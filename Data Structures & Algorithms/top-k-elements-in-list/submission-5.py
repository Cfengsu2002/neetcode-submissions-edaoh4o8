class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #time complexity: O(n) space complexity: O(n)
        hash_map=Counter(nums) #[1,1 2,2 3,3] #Correct
        # solve with max_heap
        max_heap=[]
        for key, value in hash_map.items():
            heapq.heappush(max_heap, (-value, key)) #[-3,3 -2,2 -1,1]
        answer=[] #[]
        for i in range(k):
            value, key=heapq.heappop(max_heap)
            answer.append(key)
        return answer

# Input: nums = [1,2,2,3,3,3], k = 2
# [2,3]