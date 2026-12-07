class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        target=0
        nums.sort()
        res=[]
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                for k in range(j+1, len(nums)):
                    if nums[i]+nums[j]+nums[k]==target:
                        ans=sorted([nums[i],nums[j],nums[k]])
                        if ans not in res:
                            res.append(ans)
        return res