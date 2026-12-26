class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        seen = {}

        for num in nums :
            seen[num] = seen.get(num , 0) + 1

        for key , value in seen.items() :
            if seen [key] == 1:
                return key
        