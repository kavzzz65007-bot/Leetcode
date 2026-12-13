class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        result = {}
        for str in strs:
            key = " ".join(sorted(str))
            if key in result :
                result[key].append(str)
            else:
                result[key] = [str]

        return list(result.values())
        