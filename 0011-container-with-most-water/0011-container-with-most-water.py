class Solution:
    def maxArea(self, height: list[int]) -> int:
        max_area = 0
        left = 0
        right = len(height) - 1

        while left < right:
            length = right - left
            breadth = min(height[left],height[right])

            area = length*breadth

            max_area = max(area , max_area)
            if height[left] < height[right]:
                left += 1
            else:
                right -= 1

        return max_area

            
        