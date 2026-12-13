class Solution:
    def replaceDigits(self, s: str) -> str:
        res = []
        for i in range(len(s)) :
            if s[i].isdigit() :
                res.append(chr(ord(s[i - 1]) + int(s[i])))
            else :
                res.append(s[i])    
        return ''.join(res)

        