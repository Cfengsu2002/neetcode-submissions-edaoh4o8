class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        visited=set()
        l=0
        answer=0
        for r in range(len(s)):
            while(s[r] in visited):
                visited.remove(s[l])
                l+=1    
            visited.add(s[r])
            answer=max(r-l+1, answer)
        return answer
        # space complexity: O(n)
        # time complexity: O(n)