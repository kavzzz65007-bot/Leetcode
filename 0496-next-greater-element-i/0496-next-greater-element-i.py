class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        result = []
        stack = []
        seen = {}
        for num in nums2:
            while stack and num > stack[-1] :
                prev = stack.pop()
                seen[prev] = num

            stack.append(num)

        for num in nums1 :
            result.append(seen.get(num , -1))

        return result