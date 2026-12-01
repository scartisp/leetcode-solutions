class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        if len(nums) == 1:
            return [nums[:]]
        
        result = []
        for i in range(len(nums)):
            first = nums[i]
            remaining = nums[:i] + nums[i+1:]
            for perm in self.permute(remaining):
                result.append([first]+perm)
        
        return result
