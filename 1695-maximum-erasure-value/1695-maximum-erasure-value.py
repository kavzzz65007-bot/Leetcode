class Solution:
    def maximumUniqueSubarray(self, nums: list[int]) -> int:
        left = 0
        max_sum = 0
        seen = set()
        window_sum = 0
        for right in range(len(nums)):
            while nums[right] in seen :
                seen.remove(nums[left])
                window_sum -= nums[left]
                left += 1

            seen.add(nums[right])
            window_sum += nums[right]
            max_sum = max(max_sum , window_sum)

        return max_sum
