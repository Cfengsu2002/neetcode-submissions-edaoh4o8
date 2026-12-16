class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # time compexity: O(n)
      # space complexity: O(1)
        s1_pattern=defaultdict(int) 
        s2_pattern=defaultdict(int)
        window_size=len(s1) # s1 = "ab", s2 = "lecabee"
        if len(s1)>len(s2):
            return False
        l, r = 0,0 #l1, r3
        for i in range(len(s1)):
            s1_pattern[s1[r]]+=1 #
            s2_pattern[s2[r]]+=1 # 
            r+=1 
        if(s2_pattern==s1_pattern):
            return True
        while r<len(s2): 
            s2_pattern[s2[r]]+=1
            while(r-l+1>window_size): #
                s2_pattern[s2[l]]-=1
                if(s2_pattern[s2[l]]==0):
                    del s2_pattern[s2[l]]
                l+=1 #
            if(s2_pattern==s1_pattern):
                return True
            r+=1
        return False
# 妈的，off by one error
            
