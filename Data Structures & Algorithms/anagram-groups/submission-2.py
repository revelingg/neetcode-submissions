class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = defaultdict(list) #maping character count in here to the list of anagrams

        for s in strs:
            count = [0] * 26 #alphabet

            for c in s:
                count[ord(c)- ord("a")] += 1

            result[tuple(count)].append(s)
        return list(result.values())


#Breaking the code to understand it
#for each word in the list of words, create the counter that represents the entire alphabet. Within each word map the character to the position in the alphabet thats how well create the a-z frequency. afterwards well store that as key pairs and any item that has the same key will go in the tuple which will then get saved in the dictionary