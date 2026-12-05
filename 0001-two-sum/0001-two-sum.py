class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}
        
        for num in range(len(nums)):
            current = nums[num]
            complement = target - current

            if complement in seen:
                return [seen[complement],num]
            else:
                seen[current] = num
            