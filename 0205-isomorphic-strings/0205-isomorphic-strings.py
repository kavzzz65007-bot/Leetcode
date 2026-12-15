class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        seen1 = {}
        seen2 = {}

        for a , b in zip(s,t):
            if a in seen1 and seen1[a] != b:
                return False
            if b in seen2 and seen2[b] != a :
                return False

        
            seen1[a] = b
            seen2[b] = a

        return True