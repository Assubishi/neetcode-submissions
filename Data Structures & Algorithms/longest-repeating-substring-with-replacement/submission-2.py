class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        if len(s) == 0:
            return 0
        if len(s) == 1:
            return 1
        
        my_d = dict()
        l = 0
        m = 0
        e = 0
        u = 0
        for i in range(len(s)):
            if s[i] in my_d:
                my_d[s[i]] += 1
            else:
                my_d[s[i]] = 1
            u = i + 1 - l
            e = max(e, my_d[s[i]])
            if k + e < u:
                my_d[s[l]] -= 1
                l += 1
            m = max(m, i - l + 1)
            
        return m