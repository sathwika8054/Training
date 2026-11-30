class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        res=[]
        nums.sort()

        for fixedltr in range(len(nums)-2):
            if fixedltr>0 and nums[fixedltr]==nums[fixedltr-1]:
                continue
            l,r=fixedltr+1,len(nums)-1
            while l<r:
                cur_sum=nums[fixedltr]+nums[l]+nums[r]
                if cur_sum==0:
                    res.append([nums[fixedltr],nums[l],nums[r]])
                    l+=1
                    r-=1
                    while l <r and nums[l]==nums[l-1]:
                        l+=1
                    while l <r and nums[r]==nums[r+1]:
                        r-=1
                elif cur_sum<0:
                    l+=1
                else:
                    r-=1
        return res
                
