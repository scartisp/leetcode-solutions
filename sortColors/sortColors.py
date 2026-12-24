class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        low = i = 0
        high = len(nums)-1

        while i < len(nums) and low <len(nums) and high >= 0:
            while True:
                if i > low and nums[i] == 0:
                    nums[i], nums[low] = nums[low], nums[i]
                    low += 1
                elif i < high and nums[i] == 2:
                    nums[i], nums[high] = nums[high], nums[i]
                    high -= 1
                else:
                    break

            while low < len(nums) and nums[low] == 0:
                low += 1
            while high > -1 and nums[high] == 2:
                high -= 1
        
            i = max(low, i+1)
