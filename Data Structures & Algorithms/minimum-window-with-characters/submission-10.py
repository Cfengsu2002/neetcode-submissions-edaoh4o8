class Solution:
    def minWindow(self, s: str, t: str) -> str:
        t_map=defaultdict(int)
        s_map=defaultdict(int)
        t_bool=defaultdict(bool)
        for i in range(len(t)):
            t_map[t[i]]+=1 # result_pattern
            t_bool[t[i]]=False #all_true==True
        #len(t_bool)=sum(t_bool.values())
        r=0
        l=0
# -f f
# o1 u0 z0 d1 y1 X1
# x1 y1 z1
# XT yt zf
# l3 r7
        return_set=(-float('inf'),float('inf')) # -f f
        while r<len(s):
            s_map[s[r]]+=1
            if(s[r] in t_map and s_map[s[r]]>=t_map[s[r]]):
                t_bool[s[r]]=True
            while (len(t_bool) == sum(t_bool.values())):
                if(return_set[1]-return_set[0]>r-l):
                    return_set=(l,r) #2 6
                s_map[s[l]]-=1
                if(s[l] in t_map and s_map[s[l]]<t_map[s[l]]):
                    t_bool[s[l]]=False
                l+=1
            r+=1
        
        return s[return_set[0]:(return_set[1]+1)] if(return_set!=(-float('inf'),float('inf'))) else ""

                
                


            
            
        
        
        
        
        