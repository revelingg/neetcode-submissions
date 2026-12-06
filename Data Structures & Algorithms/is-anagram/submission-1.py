class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        firsthash = list(s)
        sechash = list(t)
        
        if len(firsthash) != len(sechash):
            return False
        return sorted(firsthash) == sorted(sechash)