class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_day_before=float('inf')
        answer=0 #[10,1,5,6,7,1]
        for i in range(len(prices)): #[10,1,5,6,7,1]
            answer=max(answer, prices[i]-min_day_before) # 6
            min_day_before=min(prices[i], min_day_before) # 1
        return answer