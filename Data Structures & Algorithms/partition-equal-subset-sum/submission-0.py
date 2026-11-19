class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total % 2 != 0:
            return False
        cache = {}
        def dfs(i, capacity):
            if capacity == 0:
                return True
            if i == len(nums):
                return False
            
            
            key = (i, capacity)

            if key in cache:
                return cache[key]
            
            skip = dfs(i + 1, capacity)

            capacity -= nums[i]

            include = False
            if capacity >= 0:
                include = dfs(i + 1, capacity)
            
            cache[key] = skip or include
            return cache[key]
        

        return dfs(0, total // 2)

