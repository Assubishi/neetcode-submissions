class Solution:
    def minWindow(self, s: str, t: str) -> str:
        my_d = Counter(t)
        l = 0
        s_d = dict()
        ans = ""
        m = len(s) + 1
        i = 0
        for _ in range(len(s)):
            if s[i] in s_d:
                s_d[s[i]] += 1
            else:
                s_d[s[i]] = 1
            
            while  l <= i and (s[l] not in my_d or (s[l] in s_d and s_d[s[l]] > my_d[s[l]])):
                
                s_d[s[l]] -=1
                l +=1
            
            if all(s_d.get(c, 0) >= count for c, count in my_d.items()):
                if i - l + 1 < m:
                    m = i - l + 1
                    ans = s[l:i+1]
                    
            
            i += 1
            
        
        return ans