class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        freq = []
        res = []
        result = []
        print(len(strs))
        for i in range(len(strs)):
            dic = {}
            for c in strs[i]:
                dic[c] = 1 + dic.get(c, 0)
            freq.append(dic)
            if res == []:
                lis = []
                lis.append(i)
                res.append(lis)
                result.append([strs[i]])
            else:
                for j, r in enumerate(res):
                    if freq[i] == freq[r[0]]:
                        r.append(i)
                        result[j].append(strs[i])
                        break
                    if r is res[-1]:
                        lis = []
                        lis.append(i)
                        res.append(lis)
                        result.append([strs[i]])
                        break
        return result