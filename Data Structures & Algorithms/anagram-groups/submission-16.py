class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        store = {}
        for s in strs:
            count = [0] * 26
            for ch in s:
                count[ord(ch) - ord('a')] += 1
            if tuple(count) in store:
                store[tuple(count)].append(s)
            else:
                store[tuple(count)] = [s]
        #print(store)
        return list(store.values())
        