class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        first_set = {c: s.count(c) for c in set(s) }
        second_set = {d: t.count(d) for d in set(t)}

        return first_set == second_set