class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2 != 0:
            return False
        N, M = len(nums), sum(nums) // 2
        

        dp = [False] * (M + 1)
        dp[0] = True

        for num in nums:
            curDP = [False] * (M + 1)
            curDP[0] = True
            for i in range(1, M + 1):
                skip = dp[i]
                include = False
                if i - num >= 0:
                    include = dp[i] or dp[i - num]
                
                curDP[i] = skip or include
            
            dp = curDP
        
        return dp[M]


