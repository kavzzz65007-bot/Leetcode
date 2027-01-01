class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}
        for i in range(len(nums)):
            current = nums[i]
            complement = target - current 

            if complement in seen :
                return (seen[complement] , i)

            else :
                seen[current] = i