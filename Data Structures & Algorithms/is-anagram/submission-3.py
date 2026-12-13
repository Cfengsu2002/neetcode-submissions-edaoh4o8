class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #time complexity: O(n+m)
        #space complexity: O(1)
        s_counter=Counter(s)
        t_counter=Counter(t)
        return True if (s_counter==t_counter) else False