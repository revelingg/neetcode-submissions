class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        map = defaultdict(list)

        for st in strs:
            abcs = [0] * 26

            for c in st:
                abcs[ord(c) - ord("a")] += 1
            key = tuple(abcs)
            map[key].append(st)

        return list(map.values())
