class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
    
        seen1 = {}
        seen2 = {}

        for ch in s :
            seen1[ch] = seen1.get(ch , 0) + 1
        for ch in t :
            seen2[ch] = seen2.get(ch , 0) + 1

        for ch in seen2:
            if seen2[ch] > seen1.get(ch , 0):
                return ch

