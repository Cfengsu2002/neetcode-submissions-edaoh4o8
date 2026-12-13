class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l=0
        r=len(numbers) - 1
        s=numbers
        while (l<r): #[1, 1, 1,2,2,2]
            if(target==s[l]+s[r]):
                return [l+1,r+1]
            elif(target<s[l]+s[r]):
                r-=1
            else:
                l+=1
