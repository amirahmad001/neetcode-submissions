class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        store = {}
        for el in strs:
            count = [0] * 26
            for ch in el:
                count[ord(ch)-ord('a')] += 1
            if tuple(count) in store:
                store[tuple(count)].append(el)
            else:
                store[tuple(count)] = [el]
        
        val = list(store.values())
        return val
        