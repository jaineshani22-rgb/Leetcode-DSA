class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return 1
        elif len(nums) == 0:
            return 0    

        i=0
        j=i+1

        while j < len(nums):
            if nums[i] != nums[j]:
                i +=1
                nums[i],nums[j] = nums[j],nums[i]
            j +=1
        return i+1        


       



        