class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s_d = Counter(s1) 
        l = 0
        length = len(s1) 
        t_d = dict()
        print(length)
        for i in range(len(s2)):
            if s2[i] in t_d:
                t_d[s2[i]] += 1
            else:
                t_d[s2[i]] = 1
            print(f"i - l + 1 = {i - l + 1}")
            print(t_d)
            print(s_d)
            if i - l + 1 == length:
                if t_d == s_d:
                    return True
                else:
                    t_d[s2[l]] -= 1
                    if t_d[s2[l]] == 0:
                        t_d.pop(s2[l], None)
                    l += 1
        return False