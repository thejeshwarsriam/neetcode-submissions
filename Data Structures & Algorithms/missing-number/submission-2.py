class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n=len(nums)
        actuals_array=[i for i in range(0,n+1)]
        nums.sort()
        for j in range(0,n):
            if nums[j]!=actuals_array[j]:
                return actuals_array[j]
        return actuals_array[-1]
