class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        freq = {}
        for s in strs:
            alph = [0] * 26
            key = ''
            for c in s:
                alph[ord(c) - ord('a')] += 1
            for i in range(len(alph)):
                if alph[i] > 0:
                    key += chr(i + ord('a')) + str(alph[i])   
            freq.setdefault(key, []).append(s)
        return list(freq.values())