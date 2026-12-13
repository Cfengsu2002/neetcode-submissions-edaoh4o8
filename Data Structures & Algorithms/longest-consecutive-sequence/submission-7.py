class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums=set(nums)
        largest=0 # 1 
        hash_map=defaultdict(int) #[2,1 20,1 4:3,]
        visited=set()

        for num in nums: # loop all [2,20,4,10,3,4,5]
            current_length=1 # 0
            current_num=num # 2
            if current_num-1 in hash_map:
                current_length=hash_map[current_num-1]+1
                hash_map[current_num]=current_length
                largest=max(largest, current_length)
                continue
            while current_num-1 in nums:
                current_length+=1
                current_num-=1
            hash_map[num]=current_length 
            largest=max(largest, current_length)
        return largest
                
