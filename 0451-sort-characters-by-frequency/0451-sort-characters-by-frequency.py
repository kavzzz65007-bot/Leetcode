class Solution:
    def frequencySort(self, s: str) -> str:
        seen = {}
        s_out = ""
        for ch in s :
            seen[ch] = seen.get(ch , 0) + 1

        result = sorted(seen , key = lambda x : seen[x],reverse = True)
        for ch in result :
            s_out += ch * seen[ch]

        return s_out
        