class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        nums.sort()
        
        ans = 0 ^ nums[0]
        if ans:
            return 0
        for i in range(1, len(nums)):
            if i ^ nums[i]:
                return i
        
        return len(nums)