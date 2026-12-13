class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # bucket count
        bucket_counts=[[] for i in range(1+len(nums))]
        #[[],[],[]]
        hash_map=Counter(nums)
        #[3,3, 2,2, 1,1]
        for key, value in hash_map.items():
            bucket_counts[value].append(key)
        answer=[]
        for i in range(len(bucket_counts)-1,-1,-1):
            for num in bucket_counts[i]:
                answer.append(num)
            if(len(answer)==k):
                return answer

            