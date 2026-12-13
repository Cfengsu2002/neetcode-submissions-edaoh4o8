class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort() #[-4, -1, -1, -1, 0, 1, 2]
        # nums[i] + nums[j] + nums[k] == 0, and the indices i, j and k are all distinct.
        # can have duplicate as long as i,j,k are different
        # first layer can start with the first
        num_1, num_2, num_3=0,0,0
        answer=[]
        for i1, num_1 in enumerate(nums): 
            if(i1>0 and num_1==nums[i1-1]):
                continue
            target=-num_1
            l=i1+1 #1
            r=len(nums)-1 #7
            while l<r: # 1
                if(target==nums[l]+nums[r]): 
                    answer.append([-target, nums[l], nums[r]])
                    l+=1
                    r-=1
                    while l<r and nums[l]==nums[l-1]:
                        l+=1
                elif(target<nums[l]+nums[r]):
                    r-=1
                else:
                    l+=1
        return answer
        #[-4,-3,-2,-1,-1,0,0,1,2,4]
                

            
